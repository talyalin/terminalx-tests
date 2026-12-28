const tests = DATA.tests;
const statusText = { passed: "Passed", failed: "Failed", "not run": "Not run yet" };

function add(parent, tag, text, className) {
  const element = document.createElement(tag);
  if (text) element.textContent = text;
  if (className) element.className = className;
  parent.append(element);
  return element;
}

function addSteps(parent, test) {
  const list = add(parent, "ol");
  test.steps.forEach(step => add(list, "li", step));
}

function showSummary() {
  const passed = tests.filter(test => test.status === "passed").length;
  document.getElementById("run").textContent = DATA.date
    ? `Last run on ${DATA.date}: ${passed} of ${tests.length} tests passed.`
    : `${tests.length} tests. Not run yet.`;
  if (DATA.repository.startsWith("https://")) {
    const link = document.getElementById("repository");
    link.href = DATA.repository;
    link.hidden = false;
  }
}

function showTest(test) {
  document.querySelectorAll("#list button").forEach(button =>
    button.setAttribute("aria-current", button.dataset.name === test.name));

  const detail = document.getElementById("detail");
  detail.replaceChildren();

  const screen = add(detail, "div", "", "screen");
  if (test.video) {
    const video = add(screen, "video");
    video.src = test.video;
    video.controls = true;
    video.muted = true;
    video.playsInline = true;
    video.preload = "metadata";
    video.setAttribute("aria-label", `Recording of the test: ${test.title}`);
  } else {
    add(screen, "p", "There is no recording of this test yet.");
  }

  const text = add(detail, "div", "", "text");
  add(text, "h2", test.title);
  const meta = add(text, "p", "", "meta");
  add(meta, "span", statusText[test.status], `status ${test.status}`);
  if (test.seconds) add(meta, "span", `${test.seconds} seconds`);
  add(meta, "code", test.name);

  const columns = add(text, "div", "", "columns");
  const steps = add(columns, "div");
  add(steps, "h3", "Steps");
  addSteps(steps, test);
  const expected = add(columns, "div");
  add(expected, "h3", "Expected result");
  add(expected, "div", test.expected);

  if (test.screenshot) showScreenshot(text, test);
}

function showScreenshot(parent, test) {
  add(parent, "h3", "The code next to the test", "shot-title");
  const link = add(parent, "a", "", "shot");
  link.href = test.screenshot;
  link.target = "_blank";
  const image = add(link, "img");
  image.src = test.screenshot;
  image.alt = `The code of ${test.name} and its result, next to the store in the browser`;
  add(parent, "p", "Taken at the end of the test. Click the picture to see it in full size.", "note");
}

function showList() {
  const list = document.getElementById("list");
  let area = "";
  tests.forEach(test => {
    if (test.area !== area) add(list, "h2", test.area);
    area = test.area;
    const button = add(list, "button");
    button.dataset.name = test.name;
    add(button, "span", test.title);
    add(button, "span", statusText[test.status], `status ${test.status}`);
    button.onclick = () => {
      history.replaceState(null, "", `#${test.name}`);
      showTest(test);
      const video = document.querySelector("#detail video");
      if (video) video.play().catch(() => {});
      if (window.innerWidth <= 860) document.getElementById("detail").scrollIntoView();
    };
  });
  showTest(tests.find(test => `#${test.name}` === location.hash) || tests[0]);
}

function showDocument() {
  const page = document.getElementById("document");
  let area = "";
  tests.forEach(test => {
    if (test.area !== area) add(page, "h2", test.area);
    area = test.area;
    const article = add(page, "article");
    add(article, "h3", test.title);
    add(article, "code", test.name);
    addSteps(article, test);
    add(article, "p", `Expected result: ${test.expected}`);
    const actual = add(article, "p", "Actual result: ");
    add(actual, "span", statusText[test.status], `status ${test.status}`);
    if (test.video) {
      const link = add(add(article, "p"), "a", "Watch the recording");
      link.href = `index.html#${test.name}`;
    }
    if (test.screenshot) {
      const link = add(add(article, "p"), "a", "See the code next to the test");
      link.href = test.screenshot;
    }
  });
}

showSummary();
document.getElementById("list") ? showList() : showDocument();
