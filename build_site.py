import json
import os
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ElementTree
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
RESULTS = ROOT / "results.xml"
RECORDINGS = ROOT / "test-results"
WEBSITE = ROOT / "website"
VIDEOS = WEBSITE / "videos"
SCREENSHOTS = WEBSITE / "screenshots"
OUTPUT = ROOT / "output.txt"
CODE_VIDEO = WEBSITE / "pycharm.mp4"


def run_tests():
    RESULTS.unlink(missing_ok=True)
    command = [sys.executable, "-m", "pytest", "--video=on", f"--junitxml={RESULTS}"]
    if shutil.which("xterm"):
        run_next_to_code(command)
    else:
        subprocess.run(command, cwd=ROOT)
    if not RESULTS.exists():
        sys.exit("The tests did not run, so the site was not changed.")


def run_next_to_code(command):
    shutil.rmtree(SCREENSHOTS, ignore_errors=True)
    SCREENSHOTS.mkdir(parents=True)
    tests = " ".join(command) + f" -v -s --color=yes 2>&1 | tee {OUTPUT}"
    window = ["xterm", "-geometry", "68x38+0+0", "-b", "20", "-fa", "DejaVu Sans Mono", "-fs", "15"]
    colors = ["-bg", "#1e1e1e", "-fg", "#e6e6e6"]
    settings = {**os.environ, "SCREENSHOTS": str(SCREENSHOTS)}
    subprocess.run(window + colors + ["-e", "bash", "-c", tests], cwd=ROOT, env=settings)
    print(OUTPUT.read_text(encoding="utf-8"))


def read_results():
    results = {}
    for test in ElementTree.parse(RESULTS).iter("testcase"):
        name = test.get("name").split("[")[0]
        failed = test.find("failure") is not None or test.find("error") is not None
        results[name] = {
            "status": "failed" if failed else "passed",
            "seconds": round(float(test.get("time"))),
        }
    return results


def copy_video(name):
    folder_end = name.replace("_", "-") + "-chromium"
    for video in RECORDINGS.glob("*/*.webm"):
        if video.parent.name.endswith("-" + folder_end):
            shutil.copy(video, VIDEOS / f"{name}.webm")
            return f"videos/{name}.webm"
    return ""


def find_screenshot(name):
    if (SCREENSHOTS / f"{name}.jpg").exists():
        return f"screenshots/{name}.jpg"
    return ""


def get_repository():
    command = ["git", "remote", "get-url", "origin"]
    answer = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    address = answer.stdout.strip().removesuffix(".git")
    return address.replace("git@github.com:", "https://github.com/")


def write_site(tests):
    data = {
        "date": date.today().isoformat(),
        "repository": get_repository(),
        "code_video": CODE_VIDEO.name if CODE_VIDEO.exists() else "",
        "tests": tests,
    }
    text = json.dumps(data, indent=2, ensure_ascii=False)
    (WEBSITE / "data.js").write_text(f"const DATA = {text};\n", encoding="utf-8")


def write_document(tests):
    passed = sum(test["status"] == "passed" for test in tests)
    lines = [
        "# Test document",
        "",
        f"Last run: {date.today().isoformat()}. Passed: {passed} of {len(tests)}.",
    ]
    area = ""
    for test in tests:
        if test["area"] != area:
            area = test["area"]
            lines += ["", f"## {area}"]
        lines += ["", f"### {test['title']}", "", f"`{test['name']}`", ""]
        lines += [f"{number}. {step}" for number, step in enumerate(test["steps"], start=1)]
        lines += ["", f"**Expected result:** {test['expected']}", ""]
        lines += [f"**Actual result:** {test['status']}"]
    (WEBSITE / "TEST_DOCUMENT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    run_tests()
    results = read_results()
    if not any(result["status"] == "passed" for result in results.values()):
        sys.exit("No test passed, so the website was not changed. Can this computer open the store?")

    shutil.rmtree(VIDEOS, ignore_errors=True)
    VIDEOS.mkdir(parents=True)

    tests = json.loads((ROOT / "test_cases.json").read_text(encoding="utf-8"))
    for test in tests:
        test.update(results.get(test["name"], {"status": "not run", "seconds": 0}))
        test["video"] = copy_video(test["name"])
        test["screenshot"] = find_screenshot(test["name"])

    write_site(tests)
    write_document(tests)

    passed = sum(test["status"] == "passed" for test in tests)
    videos = sum(test["video"] != "" for test in tests)
    screenshots = sum(test["screenshot"] != "" for test in tests)
    print(f"Passed: {passed} of {len(tests)}. Videos: {videos}. Screenshots: {screenshots}.")
    print(f"Open the site: {WEBSITE / 'index.html'}")


if __name__ == "__main__":
    main()
