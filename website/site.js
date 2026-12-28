const tests = DATA.tests;
const statusText = { passed: "Passed", failed: "Failed", "not run": "Not run yet" };
const tabs = ["samples", "code", "recordings", "document"];

const samples = [
  {
    name: "test_add_product",
    about: "A full path through the store: list, product, size, cart. The name and price are read during the test and compared with the cart, so nothing is written in advance.",
  },
  {
    name: "test_change_quantity",
    about: "Changes a dropdown and waits for the total to become twice the price. Playwright's expect does the waiting, so the test does not depend on a fixed pause.",
  },
  {
    name: "test_sort_low_to_high",
    about: "Reads the first five prices from the page, turns them into numbers, and compares them with the same list sorted by Python.",
  },
  {
    name: "test_size_is_required",
    about: "A negative test: it tries to add a product without a size and checks that the store stops it with an error.",
  },
  {
    name: "test_empty_login",
    about: "A negative test of a form: it sends an empty login and counts the errors, one for each required field.",
  },
];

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
    ["repository", "code-link"].forEach(id => {
      const link = document.getElementById(id);
      link.href = DATA.repository;
      link.hidden = false;
    });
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
  add(text, "h3", test.title);
  const meta = add(text, "p", "", "meta");
  add(meta, "span", statusText[test.status], `status ${test.status}`);
  if (test.seconds) add(meta, "span", `${test.seconds} seconds`);
  add(meta, "code", test.name);

  const columns = add(text, "div", "", "columns");
  const steps = add(columns, "div");
  add(steps, "h4", "Steps");
  addSteps(steps, test);
  const expected = add(columns, "div");
  add(expected, "h4", "Expected result");
  add(expected, "div", test.expected);

  if (test.screenshot) showScreenshot(text, test);
}

function showScreenshot(parent, test) {
  add(parent, "h4", "The code next to the test", "shot-title");
  addPicture(parent, test.screenshot, `The code of ${test.name} and its result, next to the store in the browser`);
  add(parent, "p", "Taken at the end of the test. Click the picture to see it in full size.", "note");
}

function showList() {
  const list = document.getElementById("list");
  let area = "";
  tests.forEach(test => {
    if (test.area !== area) add(list, "h3", test.area);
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
  showTest(tests[0]);
}

function showDocument() {
  const page = document.getElementById("document-list");
  let area = "";
  tests.forEach(test => {
    if (test.area !== area) add(page, "h3", test.area, "area");
    area = test.area;
    const article = add(page, "article");
    add(article, "h4", test.title);
    add(article, "code", test.name);
    addSteps(article, test);
    add(article, "p", `Expected result: ${test.expected}`);
    const actual = add(article, "p", "Actual result: ");
    add(actual, "span", statusText[test.status], `status ${test.status}`);
    const link = add(add(article, "p", "", "watch"), "a", "Watch the recording");
    link.href = `#${test.name}`;
  });
}

function addPicture(parent, address, text) {
  const link = add(parent, "a", "", "shot");
  link.href = address;
  link.target = "_blank";
  const image = add(link, "img");
  image.src = address;
  image.alt = text;
  image.loading = "lazy";
}

function showSamples() {
  const page = document.getElementById("samples-list");
  samples.forEach(sample => {
    const test = tests.find(test => test.name === sample.name);
    const article = add(page, "article", "", "sample");
    const text = add(article, "div", "", "sample-text");
    const title = add(text, "div");
    add(title, "h3", test.title);
    add(title, "span", statusText[test.status], `status ${test.status}`);
    add(text, "p", sample.about);
    if (test.screenshot) {
      addPicture(article, test.screenshot, `The code of ${test.name} and its result, next to the store in the browser`);
    }
    const link = add(article, "a", "Watch the recording");
    link.href = `#${test.name}`;
  });
}

function showCode() {
  if (!DATA.code_video) return;
  document.querySelector(".tabs [href='#code']").hidden = false;
  document.getElementById("code-video").src = DATA.code_video;
}

function showTab() {
  const name = location.hash.slice(1);
  const test = tests.find(test => test.name === name);
  const open = test ? "recordings" : tabs.includes(name) && (name !== "code" || DATA.code_video) ? name : "samples";
  tabs.forEach(tab => {
    document.getElementById(`tab-${tab}`).hidden = tab !== open;
    document.querySelector(`.tabs [href="#${tab}"]`).setAttribute("aria-current", tab === open);
  });
  if (test) showTest(test);
  const top = document.querySelector(".tabs").offsetTop;
  if (window.scrollY > top) window.scrollTo(0, top);
}

showSummary();
showSamples();
showCode();
showList();
showDocument();
showTab();
window.addEventListener("hashchange", showTab);
