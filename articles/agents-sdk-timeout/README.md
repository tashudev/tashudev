# When a 200 ms idle timeout takes almost two seconds

**Independent reproduction · OpenAI Agents Python SDK 0.30.0 · December 29, 2026**

A timeout should not leave a caller waiting on subprocess cleanup. I investigated the already-public [OpenAI Agents SDK issue #7098](https://github.com/openai/openai-agents-python/issues/7098), using a local mock CLI rather than an API or live Codex session.

## Measured result

| Repetition | Normal CLI | Descendant inherits stdout/stderr |
| --- | ---: | ---: |
| 1 | 83 ms | 1,892 ms |
| 2 | 85 ms | 1,873 ms |
| 3 | 107 ms | 1,926 ms |
| **Median** | **85 ms** | **1,892 ms** |

All three controls returned their expected event. All three descendant cases eventually raised the expected idle-timeout error, but returned to the caller well after the configured **200 ms** idle interval (median wall time approximately 9.5× the configured interval). The descendant intentionally self-exits after 1.8 seconds, so this bounded fixture does not claim to demonstrate an infinite hang.

## What happened

```mermaid
sequenceDiagram
    participant A as Calling application
    participant S as SDK
    participant P as Mock CLI
    participant D as Descendant
    A->>S: Run with 200 ms idle timeout
    S->>P: Start process with stdout/stderr pipes
    P->>D: Spawn finite child inheriting pipes
    P-->>S: Parent exits
    Note over S,D: Child keeps pipe handles open
    Note over S: Idle interval expires
    D-->>S: Child exits; pipe EOF
    S-->>A: RuntimeError after cleanup
```

The released implementation terminates the direct subprocess, then drains stdout/stderr until EOF in the main cleanup path. A surviving descendant can retain the inherited pipe handles. The issue reporter identified this mechanism; this experiment independently confirms the idle-timeout symptom for a finite descendant. The SDK already has a separate pipe-discard helper used on stdin-write failures, which makes lifecycle ownership a useful area for further investigation.

## Run the evidence

Linux, Python 3.12.16, `openai-agents==0.30.0`:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install 'openai-agents==0.30.0'
python reproduce.py
```

- [Executable reproduction](./reproduce.py)
- [Raw measured JSON](./evidence.json)
- [Upstream issue and original report](https://github.com/openai/openai-agents-python/issues/7098)
- [Contribution policy](https://github.com/openai/openai-agents-python/blob/main/CONTRIBUTING.md)

No API keys, network requests during the experiment, production data, or real Codex processes were needed. Timings are local wall-clock observations, not a performance benchmark. The separate explicit cancellation and async-generator-close paths mentioned upstream were not tested here. No fix, upstream acceptance, or affiliation with OpenAI is claimed. Under the repository's collaborator-only PR policy, this is an independent evidence case study, not a proposed upstream PR.

**Harshit Shah · [@tashudev](https://github.com/tashudev)**  
AI-assisted experiment and documentation. Scope: repeatable software reliability evidence.
