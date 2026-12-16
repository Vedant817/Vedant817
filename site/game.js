"use strict";
const $ = (id) => document.getElementById(id);
const stats = window.activity;
const root = "https://github.com/Vedant817/";
const stops = [
  [
    76,
    172,
    "Home",
    "Pip • Trail guide",
    "I’m Vedant. I build backends that still make sense when a worker crashes or a request arrives twice. Pip, the rabbit with the red scarf, is your guide.",
    "Start with the API lab, or take the bridge to the station. Each stop adds a stamp to your bag.",
    "My website",
    "https://vedantmahajan.vercel.app/",
  ],
  [
    224,
    151,
    "API lab",
    "Mira • Dispatcher",
    "Two riders accept the same delivery. Who gets it?",
    "The Go dispatch service handles concurrent assignments and repeat requests. An AI planner can propose a change. The service decides whether to apply it.",
    "Read the Go service",
    root + "swiggy-dispatch-copilot",
  ],
  [
    382,
    162,
    "Station",
    "Finch • Conductor",
    "If a train arrives twice, do you deliver the same message twice?",
    "Follow a notification from a TypeScript producer into RabbitMQ and out through the consumer. Look for the boundary between processing a message and acknowledging it.",
    "Inspect the queue",
    root + "RabbitMQ-Notification-Service/tree/master/src",
  ],
  [
    521,
    172,
    "Sync tower",
    "Nia • Keeper",
    "How do you sync the same note between two devices without showing the server the text?",
    "Sealed Sync pairs an Obsidian plugin with an API. Edits travel between devices while the server handles encrypted content.",
    "Explore Sealed Sync",
    root + "obsisync",
  ],
  [
    132,
    276,
    "Archive",
    "Otto • Archivist",
    "What happens between typing SET and reading a value back?",
    "I built a Redis-like database in TypeScript to study command parsing, memory, persistence and replication. Follow a command through the source.",
    "Open the database",
    root + "Redis-Architecture",
  ],
  [
    324,
    265,
    "Workshop",
    "Uma • Mechanic",
    "How can two coding agents work on the same repository without stepping on each other?",
    "Vesper connects Grok Bot to native coding agents. Separate Git worktrees isolate edits and persistent sessions keep the work accessible.",
    "Explore Vesper",
    root + "vesper-grok-bot-bridge",
  ],
  [
    484,
    277,
    "Post office",
    "Sol • Postmaster",
    "Letters from the open-source trail.",
    "Browse my recently merged pull requests below. I’m also happy to talk about queues, agent tools and interesting failure modes.",
    "Email Vedant",
    "mailto:vedantmahajan271@gmail.com",
  ],
].map(([x, y, name, npc, line, detail, link, url]) => ({
  x,
  y,
  name,
  npc,
  line,
  detail,
  link,
  url,
}));
const canvas = document.querySelector("canvas"),
  ctx = canvas.getContext("2d");
ctx.imageSmoothingEnabled = false;
const view = $("viewport"),
  world = $("world"),
  modal = document.querySelector("dialog");
const actor = { x: 274, y: 211 },
  keys = new Set(),
  art = {};
let route = [],
  destination = -1,
  near = -1,
  selected = 0,
  facing = 1,
  moving = false;
let reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
let sound,
  musicTimer,
  timer = 0,
  tick = 0,
  last = 0,
  frameId,
  ready = false;
const trials = {
  1: [
    "Dispatch",
    "Both riders read “available” at the same time. Choose the update that can only succeed once.",
    [
      "Read again, then write",
      "Claim only if still available in one atomic write",
    ],
    1,
    "Another request can slip between a read and a write. Try one indivisible operation.",
    "Only the winner changes the row. The losing request sees that no row matched.",
  ],
  2: [
    "Delivery",
    "A worker committed a credit, then crashed before acknowledging the message. The broker sends it again.",
    [
      "Store the message ID and credit in one transaction",
      "Increase the retry delay",
    ],
    0,
    "Waiting longer still applies the same credit twice. How could the database recognize it?",
    "A unique message ID prevents the second transaction from applying another credit.",
  ],
  3: [
    "Sync",
    "The server must store a note without reading it. Where should encryption happen?",
    ["On the server after upload", "On the device before upload"],
    1,
    "The server has already seen the plaintext by then.",
    "The device sends ciphertext and keeps the key. The server can store the encrypted note.",
  ],
  4: [
    "Archive",
    "A write exists only in RAM. The machine loses power. What could restore that write on restart?",
    [
      "A durable log flushed before acknowledging",
      "An in-memory copy with a longer TTL",
    ],
    0,
    "Both copies disappear when power goes out. A TTL only controls expiration.",
    "The process can replay the durable log to reconstruct the value.",
  ],
  5: [
    "Workshop",
    "Two agents need separate working directories and a shared Git object database.",
    [
      "Open two terminals in the same checkout",
      "Give each branch its own worktree",
    ],
    1,
    "Both terminals still edit the same files.",
    "Each worktree has its own checked-out files and index. You still review conflicts when merging.",
  ],
};
let visited = new Set(),
  earned = new Set();
try {
  const saved = JSON.parse(localStorage.getItem("route817-v1") || "{}");
  visited = new Set(
    (saved.stamps || []).filter((i) => Number.isInteger(i) && stops[i]),
  );
  earned = new Set(
    (saved.earned || []).filter((i) => visited.has(i) && trials[i]),
  );
  if (typeof saved.reduced === "boolean") reduced = saved.reduced;
  if (Number.isInteger(saved.last) && stops[saved.last]) {
    selected = saved.last;
    actor.x = stops[selected].x;
    actor.y = stops[selected].y + 10;
  }
} catch {}
function save() {
  try {
    localStorage.setItem(
      "route817-v1",
      JSON.stringify({
        stamps: [...visited],
        earned: [...earned],
        last: visited.has(selected) ? selected : null,
        reduced,
      }),
    );
  } catch {
    $("count").title = "Progress available for this session only";
  }
}
function node(tag, content = "", cls = "") {
  const el = document.createElement(tag);
  el.textContent = content;
  el.className = cls;
  return el;
}
function link(label, url, cls = "") {
  const a = node("a", label, cls);
  a.href = url;
  return a;
}
function addPRs(container, n) {
  for (const pr of stats.prs.slice(0, n)) {
    const a = link(pr.title, pr.url, "pr");
    a.append(node("small", pr.repo + " · " + pr.date));
    container.append(a);
  }
}
function showQuest(container) {
  const q = stats.quest;
  const title = q ? "Open quest" : "Latest push";
  const item = link(
    q?.title ?? stats.latest.name,
    q?.url ?? stats.latest.url,
    "quest-link",
  );
  item.append(
    node(
      "small",
      q
        ? q.repo + " · Open PR updated " + q.updated
        : stats.latest.pushedAt.slice(0, 10),
    ),
  );
  container.append(node("strong", title, "small"), item);
}
function summary() {
  showQuest($("quest"));
  $("stats").replaceChildren();
  const row = node("div", "", "row");
  row.append(
    node("strong", "LV " + stats.level),
    node(
      "span",
      stats.xp.toLocaleString() + " XP · " + stats.remaining + " to next level",
    ),
    node("span", stats.merged + " public PRs merged"),
  );
  const progress = node("progress");
  progress.max = 250;
  progress.value = stats.xp % 250;
  progress.setAttribute("aria-label", "Progress to next level");
  const weeks = node("div", "", "weeks");
  for (const v of stats.weeks) {
    const bar = node("div"),
      fill = node("i");
    fill.style.height = (90 * v) / Math.max(1, ...stats.weeks) + "px";
    bar.append(fill, String(v));
    weeks.append(bar);
  }
  $("stats").append(
    row,
    progress,
    weeks,
    node(
      "small",
      "Eight weeks of GitHub contributions, oldest first, through " +
        stats.through +
        " UTC. One contribution earns 1 XP. Each level takes 250 XP.",
    ),
    node(
      "small",
      "Snapshot " +
        stats.updated.slice(0, 10) +
        " at " +
        stats.updated.slice(11, 16) +
        " IST · totals since 2015",
    ),
  );
  $("history").append(
    link("Latest project push · " + stats.latest.name, stats.latest.url),
    node("h3", "Recently merged"),
  );
  addPRs($("history"), 5);
  stops.forEach((s, i) => {
    const entry = node("article");
    entry.append(
      node("small", "0" + (i + 1) + " / " + s.name, "small"),
      node("h3", s.line),
      node("p", s.detail),
      link(s.link + " ↗", s.url),
    );
    $("projects").append(entry);
  });
}
function tone(hz, duration = 0.16, gain = 0.045) {
  if (!sound || sound.state !== "running") return;
  const osc = sound.createOscillator(),
    vol = sound.createGain(),
    t = sound.currentTime;
  osc.type = "triangle";
  osc.frequency.value = hz;
  vol.gain.setValueAtTime(gain, t);
  vol.gain.exponentialRampToValueAtTime(0.0001, t + duration);
  osc.connect(vol).connect(sound.destination);
  osc.start();
  osc.stop(t + duration);
}
$("music").onclick = async () => {
  sound ??= new AudioContext();
  if (musicTimer) {
    clearInterval(musicTimer);
    musicTimer = null;
    await sound.suspend();
  } else {
    await sound.resume();
    let step = 0;
    const tune = [
      392, 494, 587, 0, 659, 587, 494, 0, 440, 523, 659, 784, 659, 0, 587, 0,
    ];
    const play = () => {
      const f = tune[step++ % tune.length];
      if (f && !document.hidden) tone(f, 0.44, 0.035);
    };
    play();
    musicTimer = setInterval(play, 370);
  }
  $("music").setAttribute("aria-pressed", String(!!musicTimer));
};
function intro(who, words) {
  $("speaker").textContent = who;
  $("message").textContent = words;
}
function popup(title, kicker) {
  keys.clear();
  route = [];
  destination = -1;
  const heading = node("h2", title);
  heading.id = "title";
  const body = $("inside");
  body.replaceChildren(node("div", kicker, "small"), heading);
  if (!modal.open) modal.showModal();
  modal.scrollTop = 0;
  return body;
}
function trial(i, body) {
  const [name, question, answers, correct, retry, success] = trials[i];
  const panel = node("section", "", "trial");
  const result = node("p");
  result.setAttribute("role", "status");
  panel.append(node("strong", name + " challenge"), node("p", question));
  function reward() {
    result.textContent = "★ " + name + " badge earned. " + success;
    panel.querySelectorAll("button").forEach((button) => button.remove());
    panel.classList.add("won");
    if (earned.size === 5) {
      $("balloon").hidden = false;
      panel.append(summitButton());
    }
  }
  answers.forEach((answer, j) => {
    const option = node("button", answer, "option");
    option.onclick = () => {
      if (j !== correct) {
        result.textContent = retry;
        tone(196);
      } else {
        earned.add(i);
        save();
        tone(988);
        reward();
      }
      result.scrollIntoView({ block: "nearest" });
    };
    panel.append(option);
  });
  panel.append(result);
  if (earned.has(i)) reward();
  body.append(panel);
}
// Summit previews affect this tab only. Activity and earned milestones stay untouched.
let weather = { season: stats.season, phase: stats.phase },
  loading = 0;
function summitButton() {
  const btn = node("button", "Fly to the summit", "flight");
  btn.onclick = summit;
  return btn;
}
function summit() {
  if (earned.size !== 5) return;
  const panel = popup("Summit station", "Five badges · summit pass");
  tone(1175);
  const panorama = node("div", "", "panorama");
  const rabbit = new Image();
  rabbit.src = "pip.png";
  rabbit.alt = "Pip on the summit";
  panorama.append(rabbit);
  const desc = node(
    "p",
    "Choose a season and time to look out over the valley. Your preview lasts until you reload.",
  );
  const form = node("form", "", "weather");
  function picker(key, choices) {
    const label = node("label", key === "season" ? "Season" : "Time of day");
    const select = node("select");
    select.name = key;
    for (const choice of choices)
      select.add(new Option(choice, choice, false, choice === weather[key]));
    label.append(select);
    form.append(label);
    return select;
  }
  const season = picker("season", ["spring", "monsoon", "autumn", "winter"]);
  const phase = picker("phase", ["dawn", "day", "dusk", "night"]);
  function preview() {
    panorama.style.backgroundImage =
      "linear-gradient(" +
      tints[phase.value] +
      "," +
      tints[phase.value] +
      "),url(" +
      season.value +
      ".png)";
  }
  form.onchange = preview;
  preview();
  const apply = node("button", "Explore this valley");
  const restore = node("button", "Use India time");
  restore.type = "button";
  restore.onclick = () => {
    season.value = stats.season;
    phase.value = stats.phase;
    preview();
    form.requestSubmit();
  };
  form.onsubmit = async (e) => {
    e.preventDefault();
    const current = ++loading,
      choice = { season: season.value, phase: phase.value };
    const im = new Image();
    im.src = choice.season + ".png";
    try {
      await im.decode();
    } catch {
      desc.textContent = "Couldn’t load that valley. Try another season.";
      return;
    }
    if (current !== loading || !form.isConnected || !modal.open) return;
    art.map = im;
    weather = choice;
    updateTime();
    modal.close();
    if ($("game").hidden) location.hash = "map";
    draw();
    camera();
    view.focus();
  };
  form.append(apply, restore);
  panel.append(panorama, desc, form);
}
$("balloon").onclick = summit;
$("balloon").hidden = earned.size !== 5;
function visit(i) {
  const s = stops[i],
    fresh = !visited.has(i);
  select(i);
  visited.add(i);
  save();
  updateSigns();
  draw();
  tone(fresh ? 880 : 660);
  const body = popup(s.name, s.npc);
  intro(
    s.npc,
    "You’re at " + s.name + ". Open your bag to choose another stop.",
  );
  body.append(
    node("p", s.line),
    node("p", s.detail),
    link(s.link + " ↗", s.url, "action"),
  );
  if (i === 6) {
    showQuest(body);
    addPRs(body, 3);
  }
  if (trials[i]) trial(i, body);
  if (i === 0)
    body.append(
      link("Latest push · " + stats.latest.name, stats.latest.url, "pr"),
    );
  body.append(
    node(
      "p",
      fresh
        ? "Stamp earned! " + visited.size + " of 7 stops visited."
        : "Stamp collected · " + visited.size + "/7",
      "small",
    ),
  );
  if (visited.size === 7)
    body.append(node("p", "Trail complete! Nova will join you on the road."));
  const next = stops.findIndex((_, j) => !visited.has(j));
  if (next >= 0) {
    const btn = node("button", "Travel to " + stops[next].name);
    btn.onclick = () => {
      modal.close();
      travel(next);
    };
    body.append(btn);
  }
}
function bag() {
  const body = popup("Field bag", visited.size + " / 7 stamps");
  body.append(
    node(
      "p",
      "Today’s encounter is " +
        friendName +
        ". " +
        (stats.friend === "nova"
          ? "A rare star visitor!"
          : "Visit all seven stops to meet Nova."),
    ),
  );
  for (const [i, s] of stops.entries()) {
    const btn = node(
      "button",
      (visited.has(i) ? "✓ " : "◇ ") + s.name + " · " + s.npc.split(" • ")[1],
      "badge",
    );
    btn.onclick = () => {
      modal.close();
      if ($("game").hidden) {
        location.hash = "map";
        changeMode(false);
      }
      travel(i);
    };
    body.append(btn);
  }
  body.append(node("strong", "Engineering badges · " + earned.size + "/5"));
  body.append(
    earned.size === 5
      ? summitButton()
      : node("small", "Earn all five to unlock the summit balloon."),
  );
  for (const [id, challenge] of Object.entries(trials)) {
    body.append(
      node("div", (earned.has(Number(id)) ? "★ " : "☆ ") + challenge[0]),
    );
  }
  body.append(node("strong", "GitHub milestones"));
  for (const [label, done] of [
    ["First public merge", stats.merged >= 1],
    ["100 merged PRs", stats.merged >= 100],
    ["5,000 XP", stats.xp >= 5000],
    ["10,000 XP", stats.xp >= 10000],
  ])
    body.append(node("div", (done ? "★ " : "☆ ") + label));
}
$("pack").onclick = bag;
modal.addEventListener("click", (e) => {
  const r = modal.getBoundingClientRect();
  if (
    e.target === modal &&
    (e.clientX < r.left ||
      e.clientX > r.right ||
      e.clientY < r.top ||
      e.clientY > r.bottom)
  )
    modal.close();
});
function distance(x, y) {
  return Math.hypot(actor.x - x, actor.y - y);
}
const signs = stops.map((s, i) => {
  const btn = node("button", s.name, "sign");
  btn.style.left = s.x / 6 + "%";
  btn.style.top = (s.y - [54, 73, 73, 73, 54, 73, 54][i]) / 3.36 + "%";
  btn.onclick = () => travel(i);
  $("signs").append(btn);
  return btn;
});
function updateSigns() {
  $("count").textContent = visited.size + "/7";
  signs.forEach((btn, i) => {
    btn.classList.toggle("found", visited.has(i));
    btn.classList.toggle("near", i === near);
    btn.textContent = (visited.has(i) ? "✓ " : "") + stops[i].name;
  });
}
function nearby() {
  const i = stops.findIndex((s) => distance(s.x, s.y + 6) < 21);
  if (i === near) return;
  near = i;
  updateSigns();
  if (destination >= 0) return;
  if (i >= 0)
    intro(
      stops[i].npc,
      "Welcome to " + stops[i].name + ". Talk to me to look inside.",
    );
  else
    intro(
      friendName,
      "Tap a sign to travel, or choose a destination from your bag.",
    );
}
function walkable(x, y) {
  return (
    x >= 8 &&
    x <= 592 &&
    y >= 140 &&
    y <= 298 &&
    !(x >= 251 && x <= 297 && (y < 200 || y > 215)) &&
    !stops.some((s) => Math.abs(x - s.x) < 27 && y > s.y - 46 && y < s.y + 4) &&
    !trees.some(([a, b]) => Math.abs(a - x) < 8 && y > b - 15 && y < b + 2)
  );
}
const trees = [
  [12, 161],
  [34, 174],
  [126, 177],
  [148, 165],
  [179, 158],
  [326, 170],
  [435, 174],
  [462, 167],
  [568, 167],
  [590, 180],
  [19, 257],
  [44, 276],
  [194, 265],
  [214, 276],
  [235, 250],
  [389, 276],
  [410, 255],
  [554, 269],
  [583, 258],
  [175, 290],
];
// Breadth-first search on a four-pixel grid keeps walks on land and outside houses.
function pathTo(tx, ty) {
  const id = (x, y) => Math.round(y / 4) * 150 + Math.round(x / 4);
  const start = id(actor.x, actor.y),
    goal = id(tx, ty);
  const prev = new Int32Array(150 * 84).fill(-1),
    queue = [start];
  prev[start] = start;
  for (let j = 0; j < queue.length; j++) {
    const pos = queue[j];
    if (pos === goal) {
      const path = [];
      for (let k = goal; k !== start; k = prev[k])
        path.push([(k % 150) * 4, Math.floor(k / 150) * 4]);
      return path.reverse();
    }
    for (const k of [pos - 1, pos + 1, pos - 150, pos + 150]) {
      if (prev[k] === -1 && walkable((k % 150) * 4, Math.floor(k / 150) * 4)) {
        prev[k] = pos;
        queue.push(k);
      }
    }
  }
  return null;
}
function go(x, y, i = -1) {
  const path = walkable(x, y) ? pathTo(x, y) : null;
  if (!path) {
    route = [];
    destination = -1;
    intro(
      friendName,
      "That spot is blocked. Try the bridge or tap a building sign.",
    );
    return;
  }
  keys.clear();
  route = path;
  destination = i;
  if (i >= 0) intro(friendName, "On our way to " + stops[i].name + "…");
  if (reduced || !path.length) {
    actor.x = x;
    actor.y = y;
    route = [];
    nearby();
    camera();
    draw();
    if (i >= 0) visit(i);
  }
}
function travel(i) {
  select(i);
  const s = stops[i];
  go(s.x, s.y + 10, i);
}
function talk() {
  if (near >= 0) visit(near);
  else {
    const body = popup(friendName, "Trail guide");
    body.append(
      node(
        "p",
        "I’ll follow Pip across the valley. Choose a sign, tap a doorway, or walk to a stop. You can travel anywhere from your bag.",
      ),
    );
    const btn = node("button", "Open bag");
    btn.onclick = bag;
    body.append(btn);
  }
}
$("talk").onclick = talk;
function select(i) {
  selected = (i + 7) % 7;
  $("jump").textContent = "Visit " + stops[selected].name;
}
$("prev").onclick = () => select(selected - 1);
$("next").onclick = () => select(selected + 1);
$("jump").onclick = () => travel(selected);
canvas.onclick = (e) => {
  const r = canvas.getBoundingClientRect(),
    x = ((e.clientX - r.left) * 600) / r.width,
    y = ((e.clientY - r.top) * 336) / r.height;
  const i = stops.findIndex(
    (s) => Math.abs(s.x - x) < 32 && y > s.y - 58 && y < s.y + 6,
  );
  if (i >= 0) travel(i);
  else if (distance(x, y) < 15) talk();
  else go(x, y);
};
const directions = {
  arrowleft: [-1, 0],
  a: [-1, 0],
  arrowright: [1, 0],
  d: [1, 0],
  arrowup: [0, -1],
  w: [0, -1],
  arrowdown: [0, 1],
  s: [0, 1],
};
window.addEventListener("keydown", (e) => {
  if (modal.open || $("game").hidden || e.ctrlKey || e.metaKey || e.altKey)
    return;
  const k = e.key.toLowerCase();
  if (k in directions) {
    e.preventDefault();
    route = [];
    destination = -1;
    keys.add(k);
    view.focus({ preventScroll: true });
  } else if (k === "b") bag();
  else if (k === "escape") {
    route = [];
    destination = -1;
    intro(friendName, "Choose a sign to explore the valley.");
  } else if (
    (k === "enter" || k === " ") &&
    !e.target.closest("button,a") &&
    !e.repeat
  ) {
    e.preventDefault();
    talk();
  }
});
window.addEventListener("keyup", (e) => keys.delete(e.key.toLowerCase()));
window.addEventListener("blur", () => keys.clear());
function step(dt) {
  moving = false;
  if (modal.open) return;
  if (route.length) {
    let amount = dt * 160;
    while (route.length && amount > 0) {
      const [x, y] = route[0],
        dist = distance(x, y);
      if (x !== actor.x) facing = Math.sign(x - actor.x);
      moving = true;
      if (dist <= amount) {
        actor.x = x;
        actor.y = y;
        route.shift();
        amount -= dist;
      } else {
        actor.x += ((x - actor.x) * amount) / dist;
        actor.y += ((y - actor.y) * amount) / dist;
        break;
      }
    }
    if (!route.length && destination >= 0) visit(destination);
  } else {
    let dx = 0,
      dy = 0;
    for (const key of keys) {
      dx += directions[key][0];
      dy += directions[key][1];
    }
    if (dx || dy) {
      const speed = (dt * 86) / Math.hypot(dx, dy);
      if (dx) facing = Math.sign(dx);
      if (walkable(actor.x + dx * speed, actor.y)) actor.x += dx * speed;
      if (walkable(actor.x, actor.y + dy * speed)) actor.y += dy * speed;
      moving = true;
    }
  }
  nearby();
}
function camera() {
  view.scrollLeft = (actor.x / 600) * world.clientWidth - view.clientWidth / 2;
  fitSigns();
}
function fitSigns() {
  const left = view.scrollLeft,
    right = left + view.clientWidth;
  [...signs, $("balloon")].forEach((sign, i) => {
    if (sign.hidden) return;
    const edge = sign.offsetLeft - sign.offsetWidth / 2;
    const clipped = edge < left || edge + sign.offsetWidth > right;
    if (clipped && sign !== document.activeElement) {
      sign.style.opacity = "0";
      sign.style.pointerEvents = "none";
      return;
    }
    sign.style.pointerEvents = "auto";
    if (i === signs.length) {
      sign.style.opacity = "1";
      return;
    }
    const dy = actor.y - stops[i].y + [54, 73, 73, 73, 54, 73, 54][i];
    sign.style.opacity =
      Math.abs(actor.x - stops[i].x) < 45 && dy < 25 && dy > -27 ? ".2" : "1";
  });
}
view.addEventListener("scroll", fitSigns, { passive: true });
world.addEventListener("focusin", (e) => {
  if (e.target.matches(":focus-visible")) {
    view.scrollLeft = e.target.offsetLeft - view.clientWidth / 2;
    fitSigns();
  }
});
modal.addEventListener("close", camera);
window.addEventListener("resize", camera);
const tints = {
  day: "transparent",
  night: "#11154091",
  dusk: "#eb602140",
  dawn: "#ff934629",
};
function updateTime() {
  const original =
    weather.season === stats.season && weather.phase === stats.phase;
  $("time").textContent =
    weather.season +
    " · " +
    weather.phase +
    (original ? " in India" : " preview");
}
function draw() {
  if (!ready) return;
  const t = reduced ? 0 : timer;
  ctx.drawImage(art.map, 0, 0);
  const phase = weather.phase;
  ctx.fillStyle = tints[phase];
  ctx.fillRect(0, 0, 600, 336);
  if (phase === "night") {
    ctx.fillStyle = "#fff3b2";
    for (let i = 0; i < 52; i++)
      ctx.fillRect((i * 79) % 600, (i * 47) % 57, 1, 1);
    ctx.beginPath();
    ctx.arc(325, 27, 13, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#ffe97c";
    for (const s of stops) ctx.fillRect(s.x - 4, s.y - 13, 8, 12);
  }
  for (let i = 0; i < 9; i++) {
    ctx.fillStyle = "#edffff";
    ctx.fillRect(
      263 + ((i * 7) % 23),
      95 + ((i * 5 + Math.floor(t * 25)) % 31),
      1,
      5,
    );
  }
  if (stats.festival && weather.season === "winter")
    for (let i = 0; i < 60; i++) {
      ctx.fillStyle = ["#ff6651", "#ffe761", "#59fff9"][i % 3];
      ctx.fillRect(i * 10, 94 + (i % 5), 3, 3);
    }
  const trainX = Math.floor(620 - ((t * 32 + 163) % 720));
  ctx.drawImage(art.train, trainX, 288, 66, 24);
  if (stats.weeks.at(-1) >= 50) {
    ctx.fillStyle = "#26233c";
    ctx.fillRect(trainX + 65, 297, 44, 15);
    ctx.fillStyle = "#e1a345";
    ctx.fillRect(trainX + 67, 299, 40, 10);
    for (let i = 0; i < Math.min(5, Math.floor(stats.weeks.at(-1) / 50)); i++) {
      ctx.fillStyle = "#704343";
      ctx.fillRect(trainX + 68 + i * 8, 300, 6, 7);
    }
  }
  if (["winter", "monsoon", "autumn"].includes(weather.season)) {
    const rain = weather.season === "monsoon";
    ctx.fillStyle = rain
      ? "#c4faff90"
      : weather.season === "winter"
        ? "#ffffffbe"
        : "#ff9042";
    for (let i = 0; i < 64; i++) {
      ctx.fillRect(
        Math.floor((i * 137 + t * 9) % 600),
        Math.floor((i * 67 + t * (rain ? 88 : 12 + (i % 6))) % 336),
        rain ? 1 : 2,
        rain ? 5 : 2,
      );
    }
  }
  const x = Math.round(actor.x),
    y = Math.round(actor.y);
  ctx.fillStyle = "#251c4344";
  ctx.fillRect(x - 9, y - 2, 18, 4);
  const hop =
    moving && !reduced ? Math.abs(Math.round(Math.sin(t * 16) * 3)) : 0;
  ctx.drawImage(art.pip, x - 10, y - 23 - hop, 20, 23);
  ctx.drawImage(
    visited.size === 7 ? art.nova : art.friend,
    x - 7 - facing * 18,
    y - 13 + Math.round(Math.sin(t * 3)),
    14,
    13,
  );
}
function frame(ms) {
  const dt = Math.min(0.04, (ms - last) / 1000);
  if (ms - last >= 30) {
    last = ms;
    if (!modal.open) timer += dt;
    step(dt);
    if ((!reduced && !modal.open) || moving || tick++ < 2) draw();
    if (moving) camera();
  }
  frameId = requestAnimationFrame(frame);
}
function changeMode(list) {
  $("game").hidden = list;
  $("portfolio").hidden = !list;
  $("mapTab").setAttribute("aria-pressed", String(!list));
  $("listTab").setAttribute("aria-pressed", String(list));
  keys.clear();
  cancelAnimationFrame(frameId);
  if (!list) {
    camera();
    draw();
    frameId = requestAnimationFrame(frame);
  }
  if (["#record", "#quest"].includes(location.hash))
    $(location.hash.slice(1)).scrollIntoView();
  else window.scrollTo(0, 0);
}
$("mapTab").onclick = () => {
  location.hash = "map";
};
$("listTab").onclick = () => {
  location.hash = "portfolio";
};
window.onhashchange = () => changeMode(location.hash === "#portfolio");
function motion() {
  $("motion").setAttribute("aria-pressed", String(reduced));
  $("motion").textContent = reduced ? "Enable motion" : "Reduce motion";
  draw();
}
$("motion").onclick = () => {
  reduced = !reduced;
  save();
  motion();
};
const friendName = stats.friend[0].toUpperCase() + stats.friend.slice(1);
$("portrait").src = stats.friend + ".png";
updateTime();
intro(
  friendName,
  view.scrollWidth > view.clientWidth
    ? "Swipe to explore. Tap a sign to travel and earn a stamp."
    : "Tap a sign to travel. Each stop tells a story and earns a stamp.",
);
select(selected);
summary();
updateSigns();
motion();
Promise.all(
  Object.entries({
    map: stats.season,
    pip: "pip",
    train: "train",
    nova: "nova",
    friend: stats.friend,
  }).map(async ([id, file]) => {
    const im = new Image();
    im.src = file + ".png";
    await im.decode();
    art[id] = im;
  }),
)
  .then(() => {
    ready = true;
    changeMode(location.hash === "#portfolio");
  })
  .catch(() => changeMode(true));
