# Harshit Shah (Tashu) · AI Engineering

**GitHub:** [@tashudev](https://github.com/tashudev) · **Portfolio:** [harshitshah.dev](https://harshitshah.dev)

<div align="center">
<img src="./assets/engineering-profile.svg" width="960" alt="Harshit Shah — AI engineering and open source; reliable AI, reproducible engineering." />
</div>

<p align="center"><b>B.Tech Computer Science & Engineering · India · Class of 2027</b><br/>
<a href="https://harshitshah.dev">Portfolio ↗</a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/harshit-shah--">LinkedIn ↗</a> &nbsp;·&nbsp; <a href="mailto:harshit840hs@gmail.com">Contact ↗</a></p>

I build and maintain open-source tools for reliable AI systems, with a focus on agent evaluation, retrieval infrastructure, backend APIs and reproducible software testing. I care about the difference between a convincing demo and a verified engineering result.

**Start with evidence:** [Run a no-key reliability experiment](https://github.com/tashudev/ai-engineering-toolkit#new-durable-tool-call-recovery) · [Review a merged upstream Go contribution](https://github.com/tidert/tidert/pull/534) · [Inspect a shipped transcription contribution](https://anarlog.so/changelog/desktop/2.0.22/) · [Try a working product](https://assist-ledger-app.vercel.app/).

**[Follow @tashudev on GitHub](https://github.com/tashudev)** for reproducible AI-engineering experiments, practical agent-reliability tests, and open-source contribution updates.

---

## Start here · Featured AI engineering projects

| Project | Try it | Current status |
| --- | --- | --- |
| [AI Engineering Toolkit](https://github.com/tashudev/ai-engineering-toolkit) | [Run the durable recovery demo](https://github.com/tashudev/ai-engineering-toolkit#new-durable-tool-call-recovery) | MIT; 14 synthetic fault scenarios, 99 automated tests; v0.1.0 experimental package |
| [MCP Compatibility Lab](https://github.com/tashudev/mcp-compat-lab) | [Install and reproduce SDK checks](https://github.com/tashudev/mcp-compat-lab#real-sdk-compatibility) | MIT; AI-assisted maintainer project, v0.2.0; three official SDK/profile checks, 14 regression groups, CI verified |
| [AI Engineering Interview Notes](https://github.com/tashudev/ai-engineering-interview-notes) | [Read the notebooks and practice guides](https://github.com/tashudev/ai-engineering-interview-notes) | 780 illustrated pages, 78 practice prompts; eleven subject bundles plus one advanced notebook |

### Featured builds · Hackathon engineering

| Project | Engineering focus | Explore |
| --- | --- | --- |
| **BriefReady** · HackTheFuture | Evidence-linked requirements, human approval gates, revision-aware scope and acceptance checks. Verified build: 178 unit/API/focused tests and 26 browser regression groups. | [Live demo](https://project-cwhoz.vercel.app/) · [Source snapshot](https://github.com/tashudev/briefready-hackthefuture-r2-submission) |
| **DelayLens** · OpenVerse '26 | Shipment-delay prediction, chronological ML evaluation, capacity-aware review queue, drift analysis and custom CSV training. Historical DataCo dataset: 65,752 aggregated orders; 10/10 live API checks on Dec 29. | [Live demo](https://delaylens-ml.vercel.app/) · [Source & trained models](https://github.com/tashudev/delaylens-openverse-r2-submission) |

**Try the engineering, not just the interface.** In BriefReady, revise a requirement and inspect which approved decisions reopen. In DelayLens, replay a sample batch, adjust review capacity, and inspect the resulting risk ranking and model evidence.

<sub>AI-assisted builds. BriefReady Round 2 submission received; organizer eligibility clarification pending. DelayLens Round 2 submission received; selection decision pending. Historical/synthetic evaluations are not independent customer validation. Public snapshots are preserved exactly for event review; no prize or adoption claim.</sub>

### Maintainer activity · December 29, 2026

- Toolkit: durable SQLite recovery, [Quickcheck PR #7](https://github.com/tashudev/ai-engineering-toolkit/pull/7), and [reusable adapter PR #8](https://github.com/tashudev/ai-engineering-toolkit/pull/8) merged. [v0.1.0](https://github.com/tashudev/ai-engineering-toolkit/releases/tag/v0.1.0) is an experimental installable package and CLI: 99 tests, hosted Python 3.11/3.12 CI, and an independent sample consumer built and executed from a clean wheel. The deliberate duplicate-effect defect failed 2/3 steps before correction; all 3/3 pass afterward. [Community validation task](https://github.com/tashudev/ai-engineering-toolkit/issues/9) open for genuine feedback; no external adoption claimed.
- MCP Lab: [v0.2.0 interoperability PR #5](https://github.com/tashudev/mcp-compat-lab/pull/5) merged; three actual local official Python SDK/profile smoke checks, independent zero-invocation test, and eight CI jobs passed. [TypeScript SDK contributor task](https://github.com/tashudev/mcp-compat-lab/issues/6) open. No external adoption claimed.
- Interview notes: [2027 field-notes PR #1](https://github.com/tashudev/ai-engineering-interview-notes/pull/1) and [expanded editions PR #4](https://github.com/tashudev/ai-engineering-interview-notes/pull/4) merged, preserving 100 original pages and expanding the public illustrated collection to 780 pages.

**Want to contribute?** Start with the [toolkit's contributor guide and starter tasks](https://github.com/tashudev/ai-engineering-toolkit/blob/main/CONTRIBUTING.md#starter-contributions). Run an existing fixture, report an unexpected result with the smallest reproducible input, or suggest a source-backed correction to the study notes. Please distinguish model behavior, runtime effects and test evidence. The provided reliability fixtures need no credentials or paid API access.

---

## Reproducible case studies

- **[OpenAI Agents SDK: when a 200 ms timeout takes nearly two seconds](./articles/agents-sdk-timeout/README.md)** — independently reproduced public [issue #7098](https://github.com/openai/openai-agents-python/issues/7098) on SDK 0.30.0, Linux/Python 3.12: 3/3 controls completed; 3/3 descendant-process cases returned the 200 ms idle-timeout error after 1.87–1.93 seconds. Includes executable reproduction and raw timings; not an upstream fix or merged PR.
- **[Research-software verification pilot](https://github.com/tashudev/ai-engineering-toolkit/tree/main/examples/research-software-validation)** — two six-example suites checked eight selected synthetic scientific-data faults and two valid controls. Conventional examples detected 3/8; contract-focused examples detected 8/8; both valid controls passed. [Python 3.11/3.12 hosted replay](https://github.com/tashudev/ai-engineering-toolkit/actions/runs/52245224421) passed. Illustrative fixture, not a blinded model benchmark or proof of scientific correctness.
- **[Toolkit: incident workbench](https://github.com/tashudev/ai-engineering-toolkit/tree/main/reliability-lab#interactive-incident-workbench)** — inspect a fictional tool-call failure, retries and uncertain side effects. [Durable SQLite recovery](https://github.com/tashudev/ai-engineering-toolkit/blob/main/reliability-lab/DURABLE_RECOVERY.md) uses real local subprocess crashes before or after commit, with a stable operation identity.
- **[MCP Lab: test before pairing a server](https://github.com/tashudev/mcp-compat-lab/tree/main/integrations/sdk_smoke)** — test an explicitly trusted local stdio server without invoking tool bodies. Actual official SDK tests uncovered and corrected a legacy metadata false rejection; results cover the identified profiles only.
- **[Technical article: A timeout is not a failed transaction](./articles/reliable-ai-tool-calls.md)** — understand the invariant before choosing a retry policy.

---

## 01 &nbsp; / &nbsp; Open-source engineering

**TideRT / AI runtime infrastructure** · **Merged upstream [PR #534 ↗](https://github.com/tidert/tidert/pull/534)**  
_Implemented Chroma v2 support behind the existing RAG backend interface: configuration, collection lifecycle, indexing, retrieval, source citations, deletion, and regression coverage._ Verified against a real Chroma 1.5.9 server with deterministic local embeddings and a scripted agent, and passed 462 targeted tests/subtests on the initial implementation. Final maintainer review and merge are recorded on the PR. Full-suite and Docker verification limitations are disclosed there.

- Maintainer-assigned [issue #449](https://github.com/tidert/tidert/issues/449) → [draft PR #567](https://github.com/tidert/tidert/pull/567): deterministic six-case provider-failure injection, visible error/retry, durable conversation history and subsequent-turn recovery. Six runtime cases, six wire cases and a schedule test passed three local repeats; 13 existing regressions and Go vet passed. Observed `Retry-After` mismatch tracked separately in [issue #568](https://github.com/tidert/tidert/issues/568). Draft, pending upstream review; no merge or payment claimed. [Issue #568](https://github.com/tidert/tidert/issues/568) is separately maintainer-assigned; fix and verification are in progress.

**Stigmer / MCP developer examples** · [Open PR #4321 ↗](https://github.com/stigmer/stigmer/pull/4321)  
_A fictional ledger example with scoped HTTP access, paired entries, tool annotations and restart behavior._ 38 targeted tests passed; upstream CI awaits maintainer approval. Not merged.

**Anarlog / Voice infrastructure** · **Successor merged upstream [PR #9308 ↗](https://github.com/fastrepl/anarlog/pull/9308)**  
_Added Gemini Transcribe 1 model support, generation-specific live/recorded pairing and regression coverage._ My [original PR #9244](https://github.com/fastrepl/anarlog/pull/9244) was closed without merge; the merged successor #9308 explicitly credits that work. [Companion catalog PR #9](https://github.com/fastrepl/model-catalog/pull/9) remains open with both review findings resolved; 21/21 tests, schema validation and build passed. The Gemini transcription support shipped in [Anarlog Desktop v2.0.22](https://anarlog.so/changelog/desktop/2.0.22/), which credits my previous GitHub handle.

**ClickHouse / Loom** · [Draft PR #6928 ↗](https://github.com/ClickHouse/loom/pull/6928)  
_Bounded memory-search queries that preserve code anchors._

- 97 focused tests; two regressions reproduced on the baseline.
- **1,078 → 41 tokens** on a synthetic long prompt, measured with the actual BGE tokenizer.

**TencentDB / Agent Memory** · [Draft PR #2256 ↗](https://github.com/TencentCloud/TencentDB-Agent-Memory/pull/2256)  
_Bounded concurrent ingestion with deterministic ordering and failure isolation._

- **3,314 → 2,237 ms** in a controlled loopback fixture with unchanged call count and peak concurrency. Real-model benchmark pending.

**DVARA AI Gateway** · [PR #549 ↗](https://github.com/dvarahq/dvara-ai-gateway/pull/549) · Open, waiting for upstream dependency  
_Locale-independent A2A repository searches in Java._ Six failing regressions reproduced under Turkish locale; after the fix, 614 tests passed and one skipped across the requested Maven reactor. The maintainer confirmed that an upstream dependency change must land first; no merge claimed.

**Technical proposals awaiting maintainer feedback** (not merged work):
- [LiteLLM #61602](https://github.com/BerriAI/litellm/issues/61602) — capacity-aware routing and opt-in quota reserves.
- [Pydantic AI #20058](https://github.com/pydantic/pydantic-ai/issues/20058) — prevent rejected tool calls from resurfacing in model history.
- [Pydantic AI #20297](https://github.com/pydantic/pydantic-ai/issues/20297) — transcript responsiveness around delegated tool execution.
- [Semantic Kernel #15129](https://github.com/microsoft/semantic-kernel/issues/15129) — bounded handling of mid-session MCP authorization failure.

**More proposed fixes:** [System Design Primer · cache contract #1467](https://github.com/donnemartin/system-design-primer/pull/1467) · [cc-hooks · diagnostics redaction #25](https://github.com/basitalisandhu/cc-hooks/pull/25)

> [**Read the engineering case notes →**](./ENGINEERING.md)  
> Problem, architecture diagrams, regression strategy, measured evidence and limitations.

<sub>Status as of December 29, 2026: TideRT #534 merged; Anarlog #9244 closed without merge, while #9308 merged and credited the previous contribution. DVARA #549 waits on an upstream dependency. Open and draft items are not merged contributions. Benchmarks use controlled fixtures, not production traffic. Selected work was developed with AI assistance; linked PRs document limitations and disclosures.</sub>

---

## 02 &nbsp; / &nbsp; Products

**[Assist Ledger ↗](https://assist-ledger-app.vercel.app/)**  
Delivery evidence, software telemetry and release verification workflows.

**[AI / ML Model Lab ↗](https://aimlmodel.vercel.app/)**  
Structured extraction, NLP, agent workflows and interactive AI experiments. [DevHunt listing](https://devhunt.org/tool/model-lab-fieldnotes) · [Peerlist project](https://peerlist.io/harshit840hs/project/aiml-model-lab-fieldnotes).

**[NIU Campus ↗](https://niucampus.org/)**  
Campus collaboration, events, study materials and student assistance.

<sub>Application repositories are private; public demos are linked above.</sub>

## 03 &nbsp; / &nbsp; Research &amp; learning

**Published research:** [Adaptive Hybrid Intelligence Framework for Proactive Cross-Border Fraud Detection in Electronic Transaction Ecosystems](https://www.jsiar.com/JSIAR-O-25-10250.html) · JSIAR, October 2025 · Co-author (second author).

I am studying reliable AI systems through reproducible experiments: retrieval quality, structured outputs, model evaluation, failure recovery, and asynchronous API contracts. I keep the scope and limitations visible alongside any measured results.

## 04 &nbsp; / &nbsp; Engineering resources

- [**AI Engineering Toolkit**](https://github.com/tashudev/ai-engineering-toolkit) — model selection, architecture, evaluation and example recipes.
- [**AI Engineering Interview Notes**](https://github.com/tashudev/ai-engineering-interview-notes) — visual notebooks on LLMs, agents and system design.

## 05 &nbsp; / &nbsp; Technical focus

`Python` &nbsp; `Go` &nbsp; `Java` &nbsp; `TypeScript` &nbsp; `React` &nbsp; `Node.js` &nbsp; `SQL`

Tool calling · RAG · Structured outputs · Regression testing · Bounded concurrency · API contracts · CI · Reproducible evaluation

Interested in AI infrastructure and reliable agent systems. Open to focused code review, engineering discussions, mentorship, and remote part-time AI/software engineering opportunities.

<p align="center"><sub>BUILD THOUGHTFULLY &nbsp; / &nbsp; VERIFY BEHAVIOR &nbsp; / &nbsp; DOCUMENT EVIDENCE</sub></p>
