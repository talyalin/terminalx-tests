import json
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
CODE_VIDEO = WEBSITE / "pycharm.mp4"

EXAMPLES = [
    "test_add_product",
    "test_change_quantity",
    "test_sort_low_to_high",
    "test_size_is_required",
    "test_empty_login",
]


def run_tests():
    RESULTS.unlink(missing_ok=True)
    command = [sys.executable, "-m", "pytest", "-v", "--video=on", f"--junitxml={RESULTS}"]
    subprocess.run(command, cwd=ROOT)
    if not RESULTS.exists():
        sys.exit("The tests did not run, so the website was not changed.")


def read_results():
    results = {}
    for test in ElementTree.parse(RESULTS).iter("testcase"):
        name = test.get("name").split("[")[0]
        failed = test.find("failure") is not None or test.find("error") is not None
        results[name] = "failed" if failed else "passed"
    return results


def copy_videos():
    shutil.rmtree(VIDEOS, ignore_errors=True)
    VIDEOS.mkdir(parents=True)
    for name in EXAMPLES:
        folder_end = "-" + name.replace("_", "-") + "-chromium"
        for video in RECORDINGS.glob("*/*.webm"):
            if video.parent.name.endswith(folder_end):
                shutil.copy(video, VIDEOS / f"{name}.webm")


def write_data(results):
    tests = json.loads((ROOT / "test_cases.json").read_text(encoding="utf-8"))
    for number, test in enumerate(tests, start=1):
        test["id"] = f"TC-{number:02}"
        test["status"] = results.get(test["name"], "not run")
    data = {
        "date": date.today().isoformat(),
        "code_video": CODE_VIDEO.name if CODE_VIDEO.exists() else "",
        "examples": EXAMPLES,
        "tests": tests,
    }
    text = json.dumps(data, indent=2, ensure_ascii=False)
    (WEBSITE / "data.js").write_text(f"const DATA = {text};\n", encoding="utf-8")


def main():
    run_tests()
    results = read_results()
    passed = list(results.values()).count("passed")
    if passed == 0:
        sys.exit("No test passed, so the website was not changed. Can this computer open the store?")
    copy_videos()
    write_data(results)
    print(f"Passed: {passed} of {len(results)}. Open the website: {WEBSITE / 'index.html'}")


if __name__ == "__main__":
    main()
