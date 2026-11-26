const $ = (id) => document.getElementById(id);

async function api(url, options) {
  const res = await fetch(url, options);
  if (!res.ok) throw new Error("Request failed (" + res.status + ")");
  return res.status === 204 ? null : res.json();
}

async function run(action) {
  $("error").hidden = true;
  try {
    await action();
    await load();
  } catch (err) {
    $("error").textContent = err.message;
    $("error").hidden = false;
  }
}

async function load() {
  const tasks = await api("/api/tasks");
  $("list").replaceChildren(...tasks.map(render));
  $("empty").hidden = tasks.length > 0;
  $("count").textContent = tasks.filter((t) => !t.done).length + " pending";
}

function render(task) {
  const li = document.createElement("li");
  li.className = task.done ? "done" : "";

  const box = document.createElement("input");
  box.type = "checkbox";
  box.checked = Boolean(task.done);
  box.setAttribute("aria-label", "Done: " + task.title);
  box.onchange = () => run(() => api("/api/tasks/" + task.id, { method: "PATCH" }));

  const text = document.createElement("span");
  text.textContent = task.title;

  const del = document.createElement("button");
  del.textContent = "×";
  del.setAttribute("aria-label", "Delete: " + task.title);
  del.onclick = () => run(() => api("/api/tasks/" + task.id, { method: "DELETE" }));

  li.append(box, text, del);
  return li;
}

$("form").onsubmit = (event) => {
  event.preventDefault();
  const title = $("title").value.trim();
  if (!title) return;
  run(async () => {
    await api("/api/tasks", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title }),
    });
    $("title").value = "";
  });
};

run(async () => {});
