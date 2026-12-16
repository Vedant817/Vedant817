<p align="right"><a href="https://vedant817.github.io/Vedant817/"><img src="assets/labels/play.svg" width="127" alt="Play Route 817" /></a></p>

<div align="center">

<h1><img src="assets/labels/name.svg" width="500" alt="Vedant Mahajan" /></h1>

<p align="center">
<picture>
  <source media="(max-width: 650px)" srcset="https://raw.githubusercontent.com/Vedant817/Vedant817/main/assets/labels/intro-small.svg" />
  <img src="assets/labels/intro.svg" width="800" alt="Backend Systems · Distributed Systems · Cloud Infrastructure · AI Agents. I turn messy product ideas into APIs, workers, and queues that the next engineer can debug." />
</picture>
</p>

<p align="center">
<a href="https://vedantmahajan.vercel.app/"><img src="assets/labels/portfolio.svg" width="121" alt="Portfolio" /></a>
<a href="https://www.linkedin.com/in/vedant-mahajan-051b66170/"><img src="assets/labels/linkedin.svg" width="113" alt="LinkedIn" /></a>
<a href="mailto:vedantmahajan271@gmail.com"><img src="assets/labels/email.svg" width="88" alt="Email" /></a>
<a href="https://leetcode.com/u/Vedant817/"><img src="assets/labels/leetcode.svg" width="113" alt="LeetCode" /></a>
</p>

<p align="center">
<img src="assets/sprites/1.gif" alt="Animated Bulbasaur — data and Postgres" width="10%" /> <img src="assets/sprites/4.gif" alt="Animated Charmander — deploys and CI/CD" width="10%" /> <img src="assets/sprites/7.gif" alt="Animated Squirtle — queues and Kafka" width="10%" /> <img src="assets/sprites/25.gif" alt="Animated Pikachu — caches and Redis" width="10%" /> <img src="assets/sprites/94.gif" alt="Animated Gengar — observability, logs and traces" width="10%" /> <img src="assets/sprites/133.gif" alt="Animated Eevee — AI agents, evolves to any workflow" width="10%" />
</p>

</div>

## <img src="assets/labels/dex.svg" width="290" alt="pokedex_entry_0817" />

<details name="pokedex" open>
<summary><kbd>01</kbd> <strong>Trainer</strong> · <code>whoami</code></summary>
<br/>

| <img src="assets/labels/field.svg" width="115" alt="Dex field" /> | <img src="assets/labels/entry.svg" width="80" alt="Entry" /> |
| --- | --- |
| <img src="assets/labels/species.svg" width="116" alt="Species" /> | Backend engineer · Distributed systems |
| <img src="assets/labels/habitat.svg" width="116" alt="Habitat" /> | Production logs at 2 a.m. |
| <img src="assets/labels/abilities.svg" width="116" alt="Abilities" /> | Idempotency · Bounded retries |
| <img src="assets/labels/hidden.svg" width="116" alt="Hidden ability" /> | Spotting the missing trace |

</details>

<details name="pokedex">
<summary><kbd>02</kbd> <strong>Party</strong> · <code>team --roles</code></summary>
<br/>

| Pokémon | On call for |
| --- | --- |
| Bulbasaur | Growing the Postgres schema |
| Charmander | Keeping the build green |
| Squirtle | Draining the Kafka backlog |
| Pikachu | Charging the Redis cache |
| Gengar | Hunting ghost requests in traces |
| Eevee | Adapting agents to new tools |

</details>

<details name="pokedex">
<summary><kbd>03</kbd> <strong>Moves</strong> · <code>battle.log</code></summary>
<br/>

**A wild timeout appeared!** Your order went through, but the receipt never arrived.

- **Detect** — Check the order status before retrying.
- **Protect** — Reuse the original idempotency key so the server can recognize the retry.
- **Recover** — Return the saved receipt without placing a second order.

</details>

## <img src="assets/labels/active.svg" width="290" alt="active_threads[]" />

- `[shipped]` REST APIs, CI checks, health probes, and recovery procedures.
- `[building]` Retrieval tools for developers.
- `[studying]` Backpressure, transactional outboxes, and Kafka delivery guarantees.

## <img src="assets/labels/trace.svg" width="290" alt="request_path.trace" />

The write succeeded. The client timed out. **Is it safe to retry?**

<img src="assets/labels/path.svg" alt="request → auth → validate → queue/cache → db → emit event → trace/log/metric" />

<details>
<summary><code>debug --verbose</code> · Preflight checks</summary>
<br/>

<img src="assets/labels/reliability.svg" width="680" alt="reliability = good defaults + observability + graceful failure" />

| Component | First question |
| --- | --- |
| APIs | Can older clients still call this endpoint? |
| Queues | Can one bad message block the queue? |
| Databases | Which query slows down as the table grows? |
| Caches | What hits the database when a popular key expires? |
| Deployments | Can we roll back after the migration? |

<img src="assets/labels/model.svg" alt="mental model: product flow → API contract → data model → failure modes → observability → deploy" />

`done: verified` — evidence before victory laps.

</details>

## <img src="assets/labels/tools.svg" width="290" alt="toolchain.lock" />

<table>
<tr>
<th width="33%"><img src="assets/labels/backend.svg" alt="Backend" /></th>
<th width="33%"><img src="assets/labels/data.svg" alt="Data + Messaging" /></th>
<th width="33%"><img src="assets/labels/infra.svg" alt="Infra + Cloud" /></th>
</tr>
<tr>
<td valign="top" align="center"><picture><source media="(max-width: 650px)" srcset="https://skillicons.dev/icons?i=java,spring,nodejs,ts,python,fastapi,express&amp;perline=3" /><img src="https://skillicons.dev/icons?i=java,spring,nodejs,ts,python,fastapi,express&amp;perline=7" alt="Backend tools" /></picture></td>
<td valign="top" align="center"><picture><source media="(max-width: 650px)" srcset="https://skillicons.dev/icons?i=postgres,mysql,redis,kafka,rabbitmq,mongodb&amp;perline=3" /><img src="https://skillicons.dev/icons?i=postgres,mysql,redis,kafka,rabbitmq,mongodb&amp;perline=7" alt="Data + Messaging tools" /></picture></td>
<td valign="top" align="center"><picture><source media="(max-width: 650px)" srcset="https://skillicons.dev/icons?i=docker,kubernetes,nginx,githubactions,aws,vercel,linux&amp;perline=3" /><img src="https://skillicons.dev/icons?i=docker,kubernetes,nginx,githubactions,aws,vercel,linux&amp;perline=7" alt="Infra + Cloud tools" /></picture></td>
</tr>
</table>

<details>
<summary><code>stack --list</code> · All tools</summary>
<br/>

- Java · Spring Boot · Node.js · TypeScript · Python · FastAPI · Express.js · REST APIs
- PostgreSQL · MySQL · Redis · Kafka · RabbitMQ · MongoDB · database design
- Docker · Kubernetes · Nginx · GitHub Actions · AWS · Vercel · Linux

</details>

<p align="center">
  <br/>
  <a href="https://spotify-github-profile.kittinanx.com/api/view?uid=gepo4g5swosa0n0e2qwsvugt0&amp;redirect=true"><img src="assets/labels/radio.svg" align="middle" width="390" alt="Pokégear Radio · FM 817" /><br/><img src="https://spotify-github-profile.kittinanx.com/api/view?uid=gepo4g5swosa0n0e2qwsvugt0&amp;cover_image=true&amp;theme=spotify-embed&amp;mode=dark&amp;show_offline=false&amp;interchange=false&amp;profanity=true&amp;hide_remaster=true" align="middle" width="390" alt="Open the current track in Spotify" /></a>
</p>

<p align="center">
<br/>
<picture>
  <source media="(max-width: 650px)" srcset="https://raw.githubusercontent.com/Vedant817/Vedant817/output/compact.svg">
  <img src="https://raw.githubusercontent.com/Vedant817/Vedant817/output/report.svg" width="100%" alt="Trainer 0817 — commits, pull requests, public merges, issues, repos, stars, level and eight weeks of XP.">
</picture>
</p>
