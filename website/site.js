const tests = DATA.tests;
const tabs = DATA.code_video ? ["code", "examples", "document"] : ["examples", "document"];
const areas = [...new Set(tests.map(test => test.area))];
const statusText = { passed: "Passed", failed: "Failed", "not run": "Not run" };
const actualText = { passed: "As expected", failed: "Not as expected", "not run": "-" };

const about = {
  test_add_product: "Finds a product in the list, chooses a size and adds it to the cart. The cart must show the same name and price as the product page.",
  test_change_quantity: "Changes the quantity in the cart to 2 and waits until the total is exactly twice the price.",
  test_sort_low_to_high: "Sorts the products by price and checks that the first five prices really go from low to high.",
  test_size_is_required: "Tries to add a product without choosing a size. The store must stop it and show an error.",
  test_empty_login: "Sends the login form with empty fields. The store must show an error under each required field.",
};

function add(parent, tag, text, className) {
  const element = document.createElement(tag);
  if (text) element.textContent = text;
  if (className) element.className = className;
  parent.append(element);
  return element;
}

function addList(list, items) {
  Object.entries(items).forEach(([title, text]) => {
    const item = add(list, "div");
    add(item, "dt", title);
    add(item, "dd", text);
  });
}

function count(field, value) {
  return tests.filter(test => test[field] === value).length;
}

function showStats() {
  const stats = {
    "automated tests": tests.length,
    "areas of the store": areas.length,
    "tests passed in the last run": count("status", "passed"),
    "recorded examples": DATA.examples.length,
  };
  addList(document.getElementById("stats"), stats);
}

function showCode() {
  if (!DATA.code_video) return;
  document.querySelector(".tabs [href='#code']").hidden = false;
  document.getElementById("code-video").src = DATA.code_video;
}

function showExamples() {
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const player = new IntersectionObserver(items => items.forEach(item => {
    if (!item.isIntersecting) item.target.pause();
    else if (!calm) item.target.play().catch(() => {});
  }), { threshold: 0.6 });

  DATA.examples.forEach(name => {
    const test = tests.find(test => test.name === name);
    const article = add(document.getElementById("example-list"), "article", "", "example");
    const text = add(article, "div");
    add(text, "h4", test.title);
    add(text, "p", about[name]);
    const result = add(text, "p", `${test.id} `, "result");
    add(result, "span", statusText[test.status], `status ${test.status}`);
    const video = add(article, "video");
    video.src = `videos/${name}.webm`;
    video.controls = true;
    video.muted = true;
    video.loop = true;
    video.playsInline = true;
    video.preload = "metadata";
    video.setAttribute("aria-label", `Recording of the test: ${test.title}`);
    player.observe(video);
  });
}

function addCell(row, label, text) {
  const cell = add(row, "td", text);
  cell.dataset.label = label;
  return cell;
}

function addTable(parent, area) {
  const areaTests = tests.filter(test => test.area === area);
  const group = add(parent, "details");
  group.open = area === areas[0];
  const summary = add(group, "summary", area);
  add(summary, "span", `${areaTests.length} tests`);
  const table = add(group, "table");
  const head = add(add(table, "thead"), "tr");
  ["ID", "Test case", "Priority", "Type", "Steps", "Expected result", "Actual result", "Status"].forEach(title =>
    add(head, "th", title).scope = "col");
  const body = add(table, "tbody");
  areaTests.forEach(test => {
    const row = add(body, "tr");
    addCell(row, "ID", test.id);
    const name = addCell(row, "Test case");
    add(name, "strong", test.title);
    add(name, "code", test.name);
    addCell(row, "Priority", test.priority);
    addCell(row, "Type", test.type);
    const steps = add(addCell(row, "Steps"), "ol");
    test.steps.forEach(step => add(steps, "li", step));
    addCell(row, "Expected result", test.expected);
    addCell(row, "Actual result", actualText[test.status]);
    add(addCell(row, "Status"), "span", statusText[test.status], `status ${test.status}`);
  });
}

function showSuite() {
  const facts = {
    "Last run": DATA.date,
    "Result": `${count("status", "passed")} of ${tests.length} passed, ${count("status", "failed")} failed`,
    "Priority": `${count("priority", "High")} high, ${count("priority", "Medium")} medium, ${count("priority", "Low")} low`,
    "Type": `${count("type", "Positive")} positive, ${count("type", "Negative")} negative`,
    "Environment": "Chromium, 1440 x 900, live website",
    "Preconditions": "Every test starts in a new browser page, as a guest, with an empty cart",
    "Not tested": "Payment, login with a real account, completing a registration, mobile, other browsers",
  };
  addList(document.getElementById("facts"), facts);
  areas.forEach(area => addTable(document.getElementById("suite"), area));
}

function showTab(open) {
  ["code", "examples", "document"].forEach(tab => {
    document.getElementById(`tab-${tab}`).hidden = tab !== open;
    document.querySelector(`.tabs [href="#${tab}"]`).setAttribute("aria-current", tab === open);
  });
}

function readAddress() {
  const name = location.hash.slice(1);
  if (!tabs.includes(name)) return;
  showTab(name);
  document.querySelector(".tabs").scrollIntoView();
}

function openAreas() {
  document.querySelectorAll("details").forEach(group => group.open = true);
}

showStats();
showCode();
showExamples();
showSuite();
showTab(tabs[0]);
readAddress();
window.addEventListener("hashchange", readAddress);
window.addEventListener("beforeprint", openAreas);
