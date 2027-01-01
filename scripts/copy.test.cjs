const test = require("node:test");
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const vm = require("node:vm");

const script = readFileSync(join(__dirname, "../assets/developing-with-ai/copy.js"), "utf8");

function setup(writeText, canSelect = true) {
  const sources = { login: { textContent: "gh auth login" }, prompt: { textContent: "Set up Geekdojo AI OS" } };
  const selection = {
    removeAllRanges() { this.source = null; },
    addRange(range) { this.source = range.source; },
  };
  const buttons = Object.keys(sources).map(id => {
    const classes = new Set();
    const status = { textContent: "", classList: { add: c => classes.add(c), remove: c => classes.delete(c) } };
    return {
      dataset: { copy: id }, hidden: true, textContent: id === "login" ? "Copy" : "Copy prompt",
      status, classes,
      closest: () => ({ querySelector: () => status }),
      addEventListener(name, handler) { this[name] = handler; },
    };
  });
  const document = {
    querySelectorAll: () => buttons,
    getElementById: id => sources[id],
    createRange: () => ({ selectNodeContents(source) { this.source = source; } }),
  };
  const navigator = { clipboard: writeText && { writeText } };
  vm.runInNewContext(script, { document, navigator, window: { getSelection: () => canSelect ? selection : null } });
  return { login: buttons[0], prompt: buttons[1], selection, sources };
}

test("copy feedback cannot conflict with another script on the page", () => {
  const page = vm.createContext({ document: { querySelectorAll: () => [] }, navigator: {}, window: {} });
  vm.runInContext(script, page);
  vm.runInContext("const clearCopyFeedback = () => {};", page);
});

test("a denied retry selects the exact prompt and removes the earlier success", async () => {
  const writes = [];
  const { prompt, selection, sources } = setup(async text => {
    writes.push(text);
    if (writes.length === 2) throw Error("Permission denied");
  });
  assert.equal(prompt.hidden, false);
  await prompt.click();
  assert.deepEqual(writes, [sources.prompt.textContent]);
  assert.equal(prompt.textContent, "Copied");
  assert.equal(prompt.status.textContent, "Copied to clipboard.");
  assert.ok(prompt.classes.has("copy-success"));
  await prompt.click();
  assert.equal(prompt.textContent, "Copy prompt");
  assert.equal(selection.source, sources.prompt);
  assert.match(prompt.status.textContent, /Text selected/);
  assert.ok(!prompt.classes.has("copy-success"));
});

test("manual copy works without a clipboard API and moves to the chosen text", async () => {
  const { login, prompt, selection, sources } = setup();
  await login.click();
  assert.equal(selection.source, sources.login);
  assert.match(login.status.textContent, /Text selected/);
  await prompt.click();
  assert.equal(selection.source, sources.prompt);
  assert.equal(login.status.textContent, "");
});

test("manual guidance works even when selection is unavailable", async () => {
  const { prompt } = setup(undefined, false);
  await prompt.click();
  assert.equal(prompt.textContent, "Copy prompt");
  assert.match(prompt.status.textContent, /Select the text/);
});

test("a late clipboard response cannot replace the latest result", async () => {
  for (const failed of [false, true]) {
    let finish;
    const { login, prompt, selection } = setup(text => {
      if (text === "gh auth login") return new Promise((resolve, reject) => {
        finish = failed ? reject : resolve;
      });
      return Promise.resolve();
    });
    const pending = login.click();
    await prompt.click();
    finish();
    await pending;
    assert.equal(login.textContent, "Copy");
    assert.equal(login.status.textContent, "");
    assert.equal(prompt.textContent, "Copied");
    assert.equal(selection.source, undefined);
  }
});
