<h1 align="center">Devplan Skills</h1>

<p align="center">
  <a href="https://devplan.com/book-demo/?utm_source=github&utm_medium=readme&utm_campaign=devplan-skills&utm_content=hero-graph">
    <picture>
      <source srcset="assets/readme/weaver-skills-hero.gif" type="image/gif" />
      <img src="assets/readme/weaver-skills-hero.png" width="960" alt="Weaver turns product signals into a living knowledge graph" />
    </picture>
  </a>
</p>

<h2 align="center">Your coding agent can read the repository.<br />Devplan helps it understand why the work exists.</h2>

<p align="center">
  One ambient context skill, plus 19 focused workflows for planning, customer evidence, delivery, and product decisions.
</p>

> [!IMPORTANT]
> Devplan Skills require a **Devplan workspace** and the **Devplan MCP connected to your coding agent**. The skills provide the workflows; Devplan provides the shared product context that makes their answers useful.

<p align="center">
  <a href="https://devplan.com/book-demo/?utm_source=github&utm_medium=readme&utm_campaign=devplan-skills&utm_content=hero-demo"><img src="assets/readme/button-book-demo.svg" height="44" alt="Book a demo" /></a>
  &nbsp;
  <a href="https://docs.devplan.com/mcp-integration"><img src="assets/readme/button-connect-mcp.svg" height="44" alt="Connect the Devplan MCP" /></a>
  &nbsp;
  <a href="#connect-then-install"><img src="assets/readme/button-install-skills.svg" height="44" alt="Install the skills" /></a>
</p>

| New to Devplan? | Already using Devplan? |
| --- | --- |
| [Book a demo](https://devplan.com/book-demo/?utm_source=github&utm_medium=readme&utm_campaign=devplan-skills&utm_content=new-to-devplan) and see these skills work against a real product graph. | [Connect the Devplan MCP](https://docs.devplan.com/mcp-integration), then install the pack below. |

## Connect, then install

First, connect your coding agent to Devplan using the [MCP integration guide](https://docs.devplan.com/mcp-integration).

**Recommended starting point — make your agent Devplan-aware:**

```bash
npx skills add devplaninc/devplan-skills --skill devplan-product-context
```

`devplan-product-context` quietly adds current Devplan context to ordinary product and engineering questions. You do not need to name it explicitly when current product context would improve the answer.

**Install all 19 specialized workflows too:**

```bash
npx skills add devplaninc/devplan-skills
```

Start with ordinary questions:

```text
Why are we building this feature?
```

```text
What should I know before changing this part of the product?
```

```text
What have customers said about SSO?
```

Or ask for a structured workflow:

```text
Plan this feature using the customer demand, related decisions, current work, and risks.
```

```text
Which important customer needs are still uncaptured or materially undelivered?
```

```text
Can we safely tell this customer that the feature is available today?
```

The skills can be invoked explicitly, and compatible clients can select them automatically when the request matches.

<details>
<summary><strong>Which skill should I use?</strong></summary>

- For ordinary product and engineering questions, start with `devplan-product-context`; it is designed to activate automatically.
- For a repeatable recipe or a specific artifact, use one of the focused skills below.
- If no focused skill matches, ask normally. The foundation can still bring in relevant Devplan context.

</details>

## See it in action

The skill supplies the workflow. Devplan supplies the connected evidence needed to distinguish demand, active work, delivered behavior, and residual risk.

<p align="center">
  <picture>
    <source srcset="assets/readme/devplan-terminal-demo.gif" type="image/gif" />
    <img src="assets/readme/devplan-terminal-demo.png" width="960" alt="A coding agent uses Devplan product context to build an evidence-backed enterprise SSO rollout plan" />
  </picture>
</p>

<sub>Illustrative run using fictional demo-workspace data.</sub>

## Pick your mission

| | Start here | | Start here |
| --- | --- | --- | --- |
| 🧭 **Plan work** | [`plan-with-devplan`](skills/plan-with-devplan/) | 🔎 **Find unmet demand** | [`uncaptured-demand-finder`](skills/uncaptured-demand-finder/) |
| ✅ **Verify a product claim** | [`product-answer-verifier`](skills/product-answer-verifier/) | 🚨 **Audit delivery drift** | [`plan-to-delivery-drift-auditor`](skills/plan-to-delivery-drift-auditor/) |
| 👋 **Prepare a customer brief** | [`customer-context-brief`](skills/customer-context-brief/) | ✨ **Create your own workflow** | [`create-devplan-skill`](skills/create-devplan-skill/) |

## What changes with Devplan

Without shared product context, an agent can see the prompt and the files in front of it. With Devplan, it can also connect the task to:

- what customers actually asked for;
- the decisions and assumptions that shaped the work;
- related projects, owners, acceptance criteria, and risks;
- code and delivery evidence;
- what remains uncertain, incomplete, or unsafe to claim.

```mermaid
flowchart LR
    A["Customer evidence"] --> D["Devplan product context"]
    B["Decisions and plans"] --> D
    C["Code, delivery, and risk"] --> D
    D --> E["Devplan Skill"]
    E --> F["Plan, brief, estimate, or audit"]
```

`devplan-product-context` provides that ambient context. The other skills turn it into a specific result: a plan, brief, estimate, customer update, demand analysis, or delivery audit.

> **Want to see this against your own product graph?** [Book a Devplan demo](https://devplan.com/book-demo/?utm_source=github&utm_medium=readme&utm_campaign=devplan-skills&utm_content=graph-explainer) and bring a real planning, customer, or delivery question.

## Skills

### Use Devplan context everywhere

| Skill | What it helps with |
| --- | --- |
| [`devplan-product-context`](skills/devplan-product-context/) | Quietly grounds product, customer, planning, coding, and review work in current Devplan context. |

### Plan and shape work

| Skill | What it helps with |
| --- | --- |
| [`plan-with-devplan`](skills/plan-with-devplan/) | Creates an evidence-backed product, project, launch, or experiment plan. |
| [`technical-plan-with-devplan`](skills/technical-plan-with-devplan/) | Creates an architecture- and implementation-centered technical plan. |
| [`estimate-with-devplan`](skills/estimate-with-devplan/) | Estimates remaining effort and elapsed time from scope, comparables, capacity, and complexity. |
| [`innovate-with-devplan`](skills/innovate-with-devplan/) | Selects one high-impact, feasible, non-duplicative product addition. |
| [`brief-with-devplan`](skills/brief-with-devplan/) | Produces a current brief for a project, review, meeting, or launch discussion. |

### Understand customers and demand

| Skill | What it helps with |
| --- | --- |
| [`uncaptured-demand-finder`](skills/uncaptured-demand-finder/) | Finds strong customer demand that is uncaptured or still materially undelivered. |
| [`customer-evidence-synthesis`](skills/customer-evidence-synthesis/) | Synthesizes recurring requested capabilities, workflows, and adoption blockers. |
| [`customer-context-brief`](skills/customer-context-brief/) | Summarizes one customer's needs, concerns, follow-ups, and safe product updates. |
| [`customer-release-brief`](skills/customer-release-brief/) | Connects verified releases to prior demand and drafts review-ready customer updates. |
| [`product-answer-verifier`](skills/product-answer-verifier/) | Verifies a customer-facing product claim and rewrites it into safe wording. |

### Reconcile plans with delivery reality

| Skill | What it helps with |
| --- | --- |
| [`backlog-reality-groomer`](skills/backlog-reality-groomer/) | Reconciles backlog items with current product and implementation evidence. |
| [`canonical-truth-conflict-resolver`](skills/canonical-truth-conflict-resolver/) | Resolves consequential conflicts across product and delivery records. |
| [`plan-to-delivery-drift-auditor`](skills/plan-to-delivery-drift-auditor/) | Audits whether delivered work still matches its original promise. |
| [`commitment-and-staleness-watch`](skills/commitment-and-staleness-watch/) | Finds commitments that went quiet, slipped, remain unfinished, or became blocked. |
| [`overlapping-workstream-detector`](skills/overlapping-workstream-detector/) | Finds materially overlapping projects and recommends clearer boundaries. |
| [`delivery-without-demand-detector`](skills/delivery-without-demand-detector/) | Finds substantial investment with weak demand or decision evidence. |
| [`engineering-performance-brief`](skills/engineering-performance-brief/) | Assesses engineering throughput and delivery health without overstating metric coverage. |

### Explain and extend

| Skill | What it helps with |
| --- | --- |
| [`explain-with-devplan`](skills/explain-with-devplan/) | Explains how something works and traces why it exists. |
| [`create-devplan-skill`](skills/create-devplan-skill/) | Turns a team's own repeatable product workflow into a small Devplan skill. |

## Designed for trustworthy product work

- **Evidence over confident guesses.** Important claims should trace back to readable sources.
- **Delivery states stay distinct.** Planned, merged, deployed, enabled, and customer-visible do not mean the same thing.
- **Plain language by default.** Users should not need to understand the product graph or MCP internals.
- **Read-only unless requested.** The skills do not create work or send messages merely because an analysis recommends it.
- **Honest fallbacks.** When Devplan is unavailable or evidence is incomplete, the result says so.

## Compatibility

The pack follows the [Agent Skills](https://agentskills.io) format. CI validates every skill and smoke-tests copied installation for Codex and Claude Code. Other compatible clients should be able to discover the same `SKILL.md` files, though behavior can vary by client.

## Create a skill for your workflow

After installing the pack, ask:

```text
Use $create-devplan-skill to turn this repeatable workflow into a Devplan skill: ...
```

The creator keeps the result intentionally small and reusable across your own product context.

## Update or remove

```bash
npx skills update
npx skills remove
```

## Help and feedback

- [Devplan MCP setup](https://docs.devplan.com/mcp-integration)
- [Repository issues](https://github.com/devplaninc/devplan-skills/issues)
- [Devplan](https://devplan.com)

## License

[MIT](LICENSE)
