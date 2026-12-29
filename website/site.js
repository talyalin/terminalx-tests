const tests = DATA.tests;
const tabs = ["examples", "document"];
const areas = [...new Set(tests.map(test => test.area))];
const statusText = { passed: "Passed", failed: "Failed", "not run": "Not run" };
const actualText = { passed: "As expected", failed: "Not as expected", "not run": "-" };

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
    "high priority tests": count("priority", "High"),
  };
  addList(document.getElementById("stats"), stats);
}

function showExample() {
  const test = tests.find(test => test.name === "test_add_product");
  const result = document.getElementById("example-result");
  result.textContent = `${test.id} `;
  add(result, "span", statusText[test.status], `status ${test.status}`);
  if (DATA.code_video) {
    document.getElementById("code-video").src = DATA.code_video;
    document.getElementById("code-example").hidden = false;
  }
}

function playVideos() {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const player = new IntersectionObserver(items => items.forEach(item => {
    if (item.isIntersecting) item.target.play().catch(() => {});
    else item.target.pause();
  }), { threshold: 0.6 });
  document.querySelectorAll("video").forEach(video => player.observe(video));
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
  tabs.forEach(tab => {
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
showExample();
playVideos();
showSuite();
showTab(tabs[0]);
readAddress();
window.addEventListener("hashchange", readAddress);
window.addEventListener("beforeprint", openAreas);
