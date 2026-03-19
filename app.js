const STORAGE_KEY = "project-starter-state";

const defaultState = {
  projectName: "",
  projectGoal: "",
  priorities: ["", "", ""],
  todos: [],
};

const els = {
  projectName: document.querySelector("#projectName"),
  projectGoal: document.querySelector("#projectGoal"),
  priorityList: document.querySelector("#priorityList"),
  priorityTemplate: document.querySelector("#priorityTemplate"),
  addPriorityBtn: document.querySelector("#addPriorityBtn"),
  todoInput: document.querySelector("#todoInput"),
  addTodoBtn: document.querySelector("#addTodoBtn"),
  todoList: document.querySelector("#todoList"),
  seedBtn: document.querySelector("#seedBtn"),
  clearBtn: document.querySelector("#clearBtn"),
};

let state = loadState();

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return { ...defaultState };
    const parsed = JSON.parse(raw);
    return {
      ...defaultState,
      ...parsed,
      priorities: Array.isArray(parsed.priorities) && parsed.priorities.length
        ? parsed.priorities
        : [...defaultState.priorities],
      todos: Array.isArray(parsed.todos) ? parsed.todos : [],
    };
  } catch {
    return { ...defaultState };
  }
}

function saveState() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
}

function renderPriorities() {
  els.priorityList.innerHTML = "";
  state.priorities.forEach((value, index) => {
    const fragment = els.priorityTemplate.content.cloneNode(true);
    const label = fragment.querySelector("span");
    const input = fragment.querySelector("input");
    label.textContent = `重点 ${index + 1}`;
    input.value = value;
    input.addEventListener("input", (event) => {
      state.priorities[index] = event.target.value;
      saveState();
    });
    els.priorityList.appendChild(fragment);
  });
}

function renderTodos() {
  els.todoList.innerHTML = "";
  state.todos.forEach((todo) => {
    const item = document.createElement("li");
    item.className = `todo-item${todo.done ? " done" : ""}`;

    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    checkbox.checked = todo.done;
    checkbox.addEventListener("change", () => {
      todo.done = checkbox.checked;
      saveState();
      renderTodos();
    });

    const text = document.createElement("span");
    text.textContent = todo.text;

    const removeBtn = document.createElement("button");
    removeBtn.className = "icon-button";
    removeBtn.type = "button";
    removeBtn.textContent = "删除";
    removeBtn.addEventListener("click", () => {
      state.todos = state.todos.filter((entry) => entry !== todo);
      saveState();
      renderTodos();
    });

    item.append(checkbox, text, removeBtn);
    els.todoList.appendChild(item);
  });
}

function addTodo() {
  const text = els.todoInput.value.trim();
  if (!text) return;
  state.todos.unshift({ text, done: false });
  els.todoInput.value = "";
  saveState();
  renderTodos();
}

function seedDemo() {
  state = {
    projectName: "我的第一个应用",
    projectGoal: "先做一个能运行、能记录想法、能持续迭代的小项目骨架。",
    priorities: [
      "确认应用想解决的核心问题",
      "补充 README 和运行说明",
      "完成第一个可交付页面",
    ],
    todos: [
      { text: "把项目目标写清楚", done: true },
      { text: "列出 3 个今天必须完成的动作", done: false },
      { text: "想一个下一版要加的功能", done: false },
    ],
  };
  syncInputs();
  renderPriorities();
  renderTodos();
  saveState();
}

function clearAll() {
  state = {
    ...defaultState,
    priorities: [...defaultState.priorities],
    todos: [],
  };
  syncInputs();
  renderPriorities();
  renderTodos();
  saveState();
}

function syncInputs() {
  els.projectName.value = state.projectName;
  els.projectGoal.value = state.projectGoal;
}

els.projectName.addEventListener("input", (event) => {
  state.projectName = event.target.value;
  saveState();
});

els.projectGoal.addEventListener("input", (event) => {
  state.projectGoal = event.target.value;
  saveState();
});

els.addPriorityBtn.addEventListener("click", () => {
  state.priorities.push("");
  renderPriorities();
  saveState();
});

els.addTodoBtn.addEventListener("click", addTodo);
els.todoInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter") {
    addTodo();
  }
});
els.seedBtn.addEventListener("click", seedDemo);
els.clearBtn.addEventListener("click", clearAll);

syncInputs();
renderPriorities();
renderTodos();
