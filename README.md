<a href="https://vedant817.github.io/Vedant817/"><img src="https://raw.githubusercontent.com/Vedant817/Vedant817/output/valley.svg" width="100%" alt="Play Route 817. Guide Pip the rabbit across the bridge to seven stops in Vedant’s valley."></a>

<div align="center">

**[▶ Play Route 817](https://vedant817.github.io/Vedant817/)　·　[Browse projects](https://vedant817.github.io/Vedant817/#portfolio)　·　[Recent merges](https://vedant817.github.io/Vedant817/#record)**

</div>

# Hi, I’m Vedant Mahajan

I build backend systems and tools for developers. My favorite question comes just after a demo works.

**What happens if the worker dies after it writes to the database but before it acknowledges the message?**

That’s usually where I start drawing boxes, reading logs, and making the same request twice.

## Choose a stop

Pip, my day-one bunny mascot, is waiting on the bridge. Tap a sign or walk with **WASD** or the **arrow keys**. Press **Enter** to talk and **B** to open your bag. Collect seven stamps to meet a rare companion. Earn five engineering badges to unlock the summit balloon and choose your own season and time of day.

Prefer to stay here? Open a field note below.

<details>
<summary><strong>API lab</strong> · Two riders accept the same job</summary>

Who gets the assignment? My [Go dispatch service](https://github.com/Vedant817/swiggy-dispatch-copilot) handles concurrent claims and idempotent requests. The AI planner can propose a change. The service owns the decision.

**In the bag**　Go · HTTP · concurrency · idempotency

</details>

<details>
<summary><strong>Station</strong> · A message arrives twice</summary>

Follow an email notification from the [producer](https://github.com/Vedant817/RabbitMQ-Notification-Service/blob/master/src/producer.ts) to the [consumer](https://github.com/Vedant817/RabbitMQ-Notification-Service/blob/master/src/consumer.ts). Find the acknowledgement, then imagine the process dying one line earlier. That little gap is why I care about duplicate delivery.

**In the bag**　TypeScript · RabbitMQ · workers

</details>

<details>
<summary><strong>Sync tower</strong> · Two devices edit the same note</summary>

[Sealed Sync](https://github.com/Vedant817/obsisync) pairs an Obsidian plugin with an API. Edits travel between devices while the server handles ciphertext. The interesting design question is how much the server needs to know to do its job.

**In the bag**　TypeScript · synchronization · end-to-end encryption

</details>

<details>
<summary><strong>Archive</strong> · What happens after SET?</summary>

I built a [Redis-like database in TypeScript](https://github.com/Vedant817/Redis-Architecture) to understand what sits behind a tiny command. Start with the parser and follow the write into memory, then look at what survives a restart.

**In the bag**　RESP · persistence · replication

</details>

<details>
<summary><strong>Workshop</strong> · Two coding agents, one repository</summary>

[Vesper](https://github.com/Vedant817/vesper-grok-bot-bridge) connects Grok Bot to native coding agents. Separate Git worktrees keep edits apart. Persistent sessions make it possible to come back and check what actually finished.

**In the bag**　MCP · Git worktrees · agent orchestration

</details>

## Battle history

- **A scan could run indefinitely.** I added 30-minute task timeouts to six Python flows in [Kestra Blueprints #5145](https://github.com/kestra-io/blueprints/pull/5145).
- **A filtered list used offset pagination.** I switched it to keyset pagination in [SelfGraph #1430](https://github.com/hydra-db/selfgraph/pull/1430).

[See the open quest](https://vedant817.github.io/Vedant817/#quest) · [Read the latest entries in the post office](https://vedant817.github.io/Vedant817/#record) · [All public merges](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3AVedant817+is%3Apublic)

## Training log

<picture>
  <source media="(max-width: 650px)" srcset="https://raw.githubusercontent.com/Vedant817/Vedant817/output/compact.svg">
  <img src="https://raw.githubusercontent.com/Vedant817/Vedant817/output/report.svg" width="100%" alt="GitHub XP, level, public merged pull requests and eight weekly totals, oldest first. Text version linked below.">
</picture>

One GitHub contribution earns **1 XP**. Every **250 XP** unlocks a level. The last bar includes today so far in UTC. [Read the numbers and latest project push](https://vedant817.github.io/Vedant817/#record).

<details>
<summary><strong>Trainer’s handbook</strong> · How the valley works</summary>

The valley follows Indian time. The season changes the landscape, a new companion visits each day, and a busy week adds freight to the train. Your stamps stay in your browser.

I draw the [terrain](tools/paint.py) and [characters](tools/actors.py) with Python. [GitHub Actions](https://github.com/Vedant817/Vedant817/actions/workflows/contribution-graph.yml) refreshes the images and [playable route](site/game.js) from the same [activity snapshot](https://vedant817.github.io/Vedant817/activity.json). If a fetch fails, the previous snapshot stays up.

</details>

## Post office

Send me a reproducible bug, a strange queue story, or a project you’re building.

[Email](mailto:vedantmahajan271@gmail.com) · [LinkedIn](https://www.linkedin.com/in/vedant-mahajan-051b66170/) · [Personal site](https://vedantmahajan.vercel.app/) · [LeetCode](https://leetcode.com/u/Vedant817/)
