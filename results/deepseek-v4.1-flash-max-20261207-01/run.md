# DeepSeek V4.1 Flash · Max · Run 01

**Outcome. Draft phase terminated with `E_MEI_PROTOCOL`.** The creator downloaded and launched LibreWolf and probed its graphics support. It did not reach the point of producing `draft.html` or `prompt.md`. The independent review and the revision did not start, so this run has no creative or performance comparison.

## Run conditions

| Item | Recorded value |
| --- | --- |
| Date and time | 2026-12-07, 01:06:31–01:44:59 JST (UTC+09:00) |
| Task prompt | [English prompt at `be69641`](https://github.com/2youg1/metropolis-bench/blob/be69641aa56d5f14f9af881caaf485dfb6b80155/README.md#task-prompt), with only the BGM path filled in |
| Harness | Mei `0.19.2-pre.261206`, installed with Bun 1.4.5 and invoked headlessly |
| Gateway and provider | Local Magpie, DeepSeek API, requested and served route `deepseek/deepseek-flash` |
| Model and effort | Magpie recorded DeepSeek V4.1 Flash and `max` on all 78 requests. DeepSeek's rate card identifies the API model version as `DeepSeek-V4.1-Flash-1017`. |
| Browser | LibreWolf 161.0.1-1 for Windows x86-64, fresh portable package in the creator workspace |
| Audio | `Beautiful World (2021 Remastered).flac`, operator-supplied local file, 317.4 seconds |
| Operator involvement | The formal draft session received one creator prompt. The operator observed its tool and gateway records during execution. |

## Observed browser setup

1. The creator tried release API endpoints on GitLab and GitHub, which returned HTTP 404. It then fetched the LibreWolf Windows installation page with Python and extracted the x86-64 portable ZIP link from the HTML. [LibreWolf's official download page](https://librewolf.net/installation/windows/#portable-version).
2. It downloaded the 172,654,526-byte ZIP in a single HTTPS request using Python's `urllib.request`, writing it in chunks of up to 1 MiB. The tool recorded 1,915.8 seconds for the download.
3. It extracted the ZIP in the workspace, installed GeckoDriver 0.37.1 there, and opened a visible browser session against the downloaded LibreWolf executable. Initial page probes reported absent WebGPU support and failed WebGL context creation. The creator tried additional browser sessions, page origins, and permission-related diagnostics.
4. The final model response requested a client tool named `powershell`. Mei rejected the tool name because the harness declares only `python`, and exited with code 1. Magpie recorded HTTP 200 for the model response. The unsupported call was never executed. [Mei tool contract](https://github.com/2youg1/sprawling-agents/blob/main/Mei/TOOL-CONTRACT.md).

The official run counts the time taken to acquire and configure the browser. Graphics API support was observed in the tested profiles and pages. A finished tour, playback behavior, and frame rate remain unmeasured.

## API cost

Usage comes from Magpie's Requests records matched against Mei's model responses. All matched requests were in DeepSeek's off-peak band. The published USD rates per million tokens were **$0.15** for uncached input, **$0.003** for cached input, and **$0.60** for output. Reasoning tokens are included in the output column. The request records reported zero cache-write tokens. This is an API-rate estimate and matches Magpie's displayed estimate. [DeepSeek rate card](https://api-docs.deepseek.com/quick_start/pricing/) · [Magpie usage reference](https://github.com/yetone/magpie/blob/main/docs/reference.md).

| Phase | API requests | Uncached input | Cached input | Output | Estimated USD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Draft | 78 | 61,088 | 3,267,840 | 31,639 | $0.037950120 |
| Independent review | 0 | — | — | — | — |
| Revision | 0 | — | — | — | — |
| **Formal run total** | **78** | **61,088** | **3,267,840** | **31,639** | **$0.037950120** |

Separately, a gateway smoke check and two discontinued environment setup attempts incurred an estimated **$0.009150636** across 13 requests. One attempt exposed a conflict between an operator-specified LibreWolf profile and GeckoDriver's temporary profile. The other was discontinued when the protocol changed to creator-managed browser installation. Including that setup work, the combined estimate is **$0.047100756**.

The public record contains this operator report. The local BGM, browser binaries and profiles, diagnostics, screenshots, and private session logs are excluded from the published entry.
