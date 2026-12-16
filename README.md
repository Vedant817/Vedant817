<div align="center">

<h1><img src="assets/labels/name.svg" width="620" alt="Vedant Mahajan" /></h1>

**Backend Systems · Distributed Systems · Cloud Infrastructure · AI Agents**

I compile messy product ideas into APIs, workers, queues, and deployable systems —
with boring reliability, observable failure modes, and architecture another engineer can debug.

[![Portfolio](https://img.shields.io/badge/portfolio-0b1220?style=flat&logo=vercel&logoColor=white)](https://vedantmahajan.vercel.app/)
[![LinkedIn](https://img.shields.io/badge/linkedin-0a66c2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/vedant-mahajan-051b66170/)
[![Email](https://img.shields.io/badge/email-1f6feb?style=flat&logo=gmail&logoColor=white)](mailto:vedantmahajan271@gmail.com)
[![LeetCode](https://img.shields.io/badge/leetcode-FFA116?style=flat&logo=leetcode&logoColor=black)](https://leetcode.com/u/Vedant817/)

</div>

<div align="center">

<img src="bunny_cropped.png" alt="Pixel art bunny mascot" width="150" />

<img src="assets/sprites/1.gif" alt="Animated Bulbasaur — data and Postgres" width="64" />&nbsp;<img src="assets/sprites/4.gif" alt="Animated Charmander — deploys and CI/CD" width="64" />&nbsp;<img src="assets/sprites/7.gif" alt="Animated Squirtle — queues and Kafka" width="64" /> <img src="assets/sprites/25.gif" alt="Animated Pikachu — caches and Redis" width="64" />&nbsp;<img src="assets/sprites/94.gif" alt="Animated Gengar — observability, logs and traces" width="64" />&nbsp;<img src="assets/sprites/133.gif" alt="Animated Eevee — AI agents, evolves to any workflow" width="64" />

<sub>Bulbasaur · data　 Charmander · deploys　 Squirtle · queues<br/>Pikachu · cache　 Gengar · traces　 Eevee · agents</sub>

<p><code>backend systems / queues / caches / logs / deploys</code></p>

<sub><code>mode: curious systems gremlin · logs before vibes · retries with budgets · ship, observe, tighten</code></sub>

</div>

## <img src="assets/labels/dex.svg" width="390" alt="pokedex_entry_0817" />

| Dex field | Entry |
| --- | --- |
| **Species** | Backend Engineer — Systems sub-type |
| **Category** | Distributed systems Pokémon |
| **Habitat** | Production logs, queues and deploys, around 2:00am |
| **Abilities** | Idempotency · Retry-with-budget · Graceful degradation |
| **Hidden ability** | Observability — sees the invisible failure |

## <img src="assets/labels/whoami.svg" width="390" alt="whoami --engineering" />

I work on the parts of software that keep running after the happy-path demo ends: API boundaries, worker queues, cache strategy, schema design, background jobs, deployment scripts, logs, and failure paths.

Current direction: Backend engineering with Java/Spring Boot, Node.js/TypeScript, Python, PostgreSQL, Redis, messaging systems, Docker/Kubernetes, and practical AI-agent workflows.

```text
mental model: product flow -> API contract
  -> data model -> failure modes
  -> observability -> deploy
```

## <img src="assets/labels/active.svg" width="390" alt="active_threads[]" />

- `[services]` Designing production-oriented backends with explicit contracts and boringly reliable APIs.
- `[distributed]` Studying retries, idempotency, queues, caching, consistency, and the failure modes between them.
- `[runtime]` Going deeper with Kafka/RabbitMQ, Redis, Kubernetes, observability, and secure cloud deployment.
- `[agents]` Building retrieval workflows and developer tools that automate real engineering work.

## <img src="assets/labels/rules.svg" width="390" alt="operating_principles.yaml" />

```text
build → observe → break → debug → improve → automate
```

- `workflow: real` — wire the actual path instead of hardcoding the demo.
- `failure_mode: expected` — budget retries, set timeouts, degrade gracefully, and leave useful logs.
- `complexity_budget: guarded` — keep the architecture legible before making it clever.
- `non_functionals: first_class` — security, reliability, and observability ship with the feature.
- `done: verified` — evidence before victory laps.

## <img src="assets/labels/trace.svg" width="390" alt="request_path.trace" />

<p align="center">
  <img src="assets/sprites/172.gif" width="64" alt="Pichu" />　→　
  <img src="assets/sprites/25.gif" width="64" alt="Pikachu" />　→　
  <img src="assets/sprites/26.gif" width="64" alt="Raichu" />
  <br/><strong>Idea　→　API contract　→　Distributed system</strong>
</p>

```text
request -> auth -> validate
  -> queue/cache -> db -> emit event
  -> trace/log/metric
```

| If the system has... | I start asking about... |
| --- | --- |
| APIs | contracts, validation, idempotency, versioning, rate limits |
| Queues | retries, ordering, poison messages, replay, duplicate handling |
| Databases | indexes, transactions, migrations, connection pools, slow queries |
| Caches | invalidation, TTLs, stampedes, consistency, fallback paths |
| Deployments | health checks, rollbacks, config, secrets, observability |

## <img src="assets/labels/tools.svg" width="390" alt="toolchain.lock" />

**Backend**

![Backend](https://skillicons.dev/icons?i=java,spring,nodejs,ts,python,fastapi,express&perline=7)

Java · Spring Boot · Node.js · TypeScript · Python · FastAPI · Express.js · REST APIs

**Data + Messaging**

![Data](https://skillicons.dev/icons?i=postgres,mysql,redis,kafka,mongodb&perline=7)

PostgreSQL · MySQL · Redis · Kafka · RabbitMQ · MongoDB · database design

**Infra + Cloud**

![Infra](https://skillicons.dev/icons?i=docker,kubernetes,nginx,githubactions,aws,vercel,linux&perline=7)

Docker · Kubernetes · Nginx · GitHub Actions · AWS · Vercel · Linux

**Engineering interests:** distributed systems · system design · observability · reliability engineering · event-driven architecture · AI agents · developer experience

## <img src="assets/labels/shipped.svg" width="390" alt="shipped_evidence.log" />

- Worked across backend, automation, and cloud-platform software engineering contexts.
- Built and validated REST APIs, service workflows, CI/CD-integrated checks, and database-backed systems.
- Worked with recovery-oriented flows: health checks, failover thinking, alerts, and operational readiness.
- Collaborated across software engineering, DevOps, and product boundaries while keeping implementation details appropriately scoped.

**Battle record** · [Keyset pagination in SelfGraph](https://github.com/hydra-db/selfgraph/pull/1430) · [Task timeouts in Kestra](https://github.com/kestra-io/blueprints/pull/5145)

## <img src="assets/labels/notes.svg" width="390" alt="rabbit_hole.log" />

Writing notes on: idempotent APIs, Kafka delivery semantics, Redis rate limiting, database indexing, Kubernetes probes, distributed locks, retry/backoff strategies, DNS, networking, API reliability, LLD, and system design.

```text
currently poking at:
  outbox pattern, backpressure,
  dead-letter queues, cache stampede control,
  trace IDs
```

## <img src="assets/labels/music.svg" width="390" alt="now_playing" />

[![spotify-github-profile](https://spotify-github-profile.kittinanx.com/api/view?uid=gepo4g5swosa0n0e2qwsvugt0&cover_image=true&theme=spotify-embed&show_offline=false&background_color=121212&interchange=true&profanity=true&hide_remaster=true&mode=dark&bar_color=53b14f&bar_color_cover=true)](https://github.com/kittinan/spotify-github-profile)

## <img src="assets/labels/trainer.svg" width="390" alt="trainer_card" />

<img src="https://raw.githubusercontent.com/Vedant817/Vedant817/output/trainer.svg" alt="Vedant’s trainer card with commits, pull requests, issues, repositories contributed to and stars" width="620" />

## <img src="assets/labels/stream.svg" width="390" alt="commit_stream" />

<picture>
  <source media="(max-width: 650px)" srcset="https://raw.githubusercontent.com/Vedant817/Vedant817/output/compact.svg">
  <img src="https://raw.githubusercontent.com/Vedant817/Vedant817/output/report.svg" width="100%" alt="GitHub XP, level, public merged pull requests and eight weekly totals, oldest first.">
</picture>

One GitHub contribution earns **1 XP**. Every **250 XP** unlocks a level. The last bar includes today so far in UTC.

## <img src="assets/labels/contact.svg" width="390" alt="handshake" />

[![Portfolio](https://img.shields.io/badge/Portfolio-vedantmahajan.vercel.app-0b1220?style=flat&logo=vercel&logoColor=white)](https://vedantmahajan.vercel.app/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Vedant%20Mahajan-0a66c2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/vedant-mahajan-051b66170/)
[![Email](https://img.shields.io/badge/Email-vedantmahajan271%40gmail.com-1f6feb?style=flat&logo=gmail&logoColor=white)](mailto:vedantmahajan271@gmail.com)

```text
reliability = good defaults
            + observability
            + graceful failure
```

---

[▶ Play Route 817](https://vedant817.github.io/Vedant817/) · [Open quest](https://vedant817.github.io/Vedant817/#quest) · [Recent merges](https://vedant817.github.io/Vedant817/#record)

<sub>Fan-made Pokémon theme · [Sprites](https://github.com/PokeAPI/sprites) · Press Start 2P and VT323 · GitHub stats generated in-house</sub>
