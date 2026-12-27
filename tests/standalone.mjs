// Run with node --test tests/standalone.mjs. No browser or network required.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import vm from "node:vm";

const read = file => readFileSync(new URL("../docs/" + file, import.meta.url), "utf8");
const context = vm.createContext({ window: {} });
const run = source => vm.runInContext(source, context);
run(read("words.js"));
run(read("clues.js"));
const script = read("index.html").split("<script>").at(-1).split("// Event bindings")[0];
run(script.replace("document.body.dataset.api", '""'));

test("all categories appear exactly once per cycle, without boundary repeats", () => {
  const count = Object.keys(context.window.wordGroups).length;
  let previous;
  for (let i = 0; i < 100; i++) {
    const seen = new Set();
    for (let j = 0; j < count; j++) {
      const current = run('state.category = chooseWord("", "").category.toUpperCase()');
      assert.notEqual(current, previous);
      seen.add(current);
      previous = current;
    }
    assert.equal(seen.size, count);
  }
  assert.equal(run('chooseWord("animals", "").category'), "Animals");
});

test("clues avoid answers and elimination never removes a correct key", () => {
  const {wordGroups, wordClues} = context.window;
  const check = run(`word => {
    state.word = word;
    state.keys = [...word].map(letterKey).join("");
    state.excluded.clear();
    const first = storedClue(0);
    for (let i = 0; i < 3; i++) localClue();
    return first && [...state.excluded].every(c => !state.keys.includes(c))
      && availableMisses().length >= 2;
  }`);
  for (const word of Object.values(wordGroups).flat()) {
    const answer = word.toUpperCase();
    assert.ok(check(answer), word);
    for (const clue of wordClues[answer] || []) {
      if (answer.length >= 4) assert.ok(!clue.toUpperCase().includes(answer), word);
      else assert.ok(!clue.toUpperCase().split(/[^A-Z]+/).includes(answer), word);
    }
  }
});
