// Execute the generated dashboard with a small DOM implementation. No browser,
// network or provider calls. Verify the actual rendered group/task isolation.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');

class Element {
  constructor(tag) { this.tag = tag; this.children = []; this.listeners = {}; this.selected = ''; this.textContent = ''; }
  appendChild(child) { this.children.push(child); return child; }
  replaceChildren() { this.children = []; this.selected = ''; }
  addEventListener(name, callback) { this.listeners[name] = callback; }
  get value() { return this.tag === 'select' ? this.selected || this.children[0]?.value || '' : this.selected; }
  set value(value) { this.selected = value; }
}

const html = fs.readFileSync(process.argv[2], 'utf8');
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const elements = new Map();
const document = {
  createElement: tag => new Element(tag),
  getElementById: id => {
    if (!elements.has(id)) elements.set(id, new Element(['group', 'task'].includes(id) ? 'select' : id));
    return elements.get(id);
  },
};
const context = vm.createContext({document});
vm.runInContext(script, context, {timeout: 5000});
const data = JSON.parse(vm.runInContext('JSON.stringify(DATA)', context));
const group = document.getElementById('group');
const task = document.getElementById('task');
let views = 0;
for (const id of Object.keys(data.groups)) {
  group.value = id;
  group.listeners.change();
  const tasks = task.children.map(option => option.value);
  assert.deepEqual(tasks, [...new Set(data.summary.filter(r => r.group === id).map(r => r.task))].sort());
  for (const taskId of tasks) {
    task.value = taskId;
    task.listeners.change();
    const rendered = document.getElementById('outcomes').children.map(tr => tr.children.map(td => td.textContent));
    const expected = data.summary.filter(r => r.group === id && r.task === taskId);
    assert.equal(rendered.length, expected.length);
    rendered.forEach((row, i) => assert.deepEqual(row.slice(0, 5),
      [expected[i].fault, expected[i].strategy, String(expected[i].attempts), String(expected[i].graded), String(expected[i].ungraded)]));
    const contrasts = data.comparisons.filter(r => r.group === id && r.task === taskId);
    assert.equal(document.getElementById('pairs').children.length, contrasts.length);
    views++;
  }
}
console.log(JSON.stringify({groups: Object.keys(data.groups).length, verifiedGroupTaskViews: views}));
