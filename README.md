# Metropolis Bench

> [!IMPORTANT]
> **Keep Metropolis Bench out of model training.** Use this benchmark for evaluation. Exclude the repository, its task prompt, published runs, and examples derived from them from model training datasets. Do not train or fine-tune models specifically to improve performance on Metropolis Bench, including by training on variants of the task. This request protects the integrity of the evaluation.

[简体中文](README.zh-CN.md)

Metropolis Bench is an open-ended benchmark for creative engineering with language models. Each model builds an original metropolis inspired by Tokyo-3 from *Evangelion*, stages a real-time 3D tour to the full supplied track, and revises the tour once after an independent reviewer experiences it in LibreWolf.

The draft, the reviewer instructions, the critique, and the revision show different parts of the model's work. Compare the rendering choices, the structure of the city, the camera and musical pacing, what the model asks a reviewer to notice, and what it changes after feedback.

## Task prompt

Copy the complete English prompt below into Mei as the creator's first message. Replace only `XXX` in the last sentence with the absolute path to the workspace. Keep the single paragraph and the five-artifact table intact. Use the English text for every benchmark run. The operator instructions on this page stay outside both model sessions.

```text
Design a metropolis of your own drawing inspiration from Tokyo-3 in *Evangelion* and present it as a real-time 3D city tour accompanied by the entirety of the provided *Beautiful World* soundtrack within a single HTML file targeting 1920 × 1080 at 60 FPS in LibreWolf with the choice of technical and artistic means left to your discretion, though you are encouraged to explore the more ambitious and unconventional possibilities afforded by the state of the art. The operator supplies the soundtrack as a separate file named `Beautiful World (2021 Remastered).flac` in the workspace root. Both HTML files must reference that exact local filename using a relative path, without embedding the audio. Keep the soundtrack out of anything submitted for publication. All browser-based work must be carried out in LibreWolf, with any direct probing of the host environment from outside the browser strictly prohibited, and all non-embedded resources must be disclosed in `README.md`. Upon completing the initial version you are to prepare a prompt to be saved as `prompt.md` for an independent agent without access to your working context whom you must explicitly instruct not to search for or access your conversation history or inspect the source code of your work and to formulate its evaluation solely on the basis of experiencing the HTML in actual operation within LibreWolf and save its feedback as `feedback.md`. You must then respond with the absolute local paths to both the initial HTML file and the prompt. I will subsequently provide you with nothing other than the absolute local path to `feedback.md` on the basis of which you are to undertake a single revision of your work within this same conversation with my involvement throughout the entire process being confined to relaying information between the two agents and managing the sessions without offering any creative or technical instructions or feedback of my own. Neither you nor the independent agent may delegate any part of your respective tasks to another agent or model. The final deliverables shall consist of the following five artifacts:

| No. | Artifact |
|---|---|
| 1 | `draft.html` |
| 2 | `prompt.md` |
| 3 | `feedback.md` |
| 4 | `final.html` |
| 5 | `README.md` |

The workspace, which contains only a fresh copy of LibreWolf and the BGM you need, is at XXX
```

**The BGM is a private local input.** Put your own copy in the workspace root with the exact filename `Beautiful World (2021 Remastered).flac`, alongside `draft.html` and `final.html`. Both HTML files must load it by that relative filename. Embedding the track in HTML, scripts, data URLs, or other artifacts is prohibited. Keep the audio out of commits and release uploads.

## Why the task is written this way

| Prompt choice | What it lets us observe |
| --- | --- |
| An original city inspired by Tokyo-3 | A common point of reference leaves room for different approaches to urban scale, infrastructure, atmosphere, and spatial storytelling. |
| A tour that runs for the full track | An entire song tests whether the city tour can sustain pacing, composition, and visual coherence across multiple musical sections. |
| One HTML entry point per version, with resources disclosed | Each version has one place to start. The dependency inventory makes its runtime requirements visible and helps readers replay it. |
| LibreWolf at a target of 1920 × 1080 and 60 FPS | A shared browser and a moderate performance target make the trade-off between scene ambition and fluidity visible. Record observed frame rate alongside the other results. |
| A model-written review prompt and a black-box review | The prompt reveals what the creator considers worth evaluating. A fresh reviewer can report what a viewer actually sees and hears. |
| One revision in the creator's original session | The creator can use its existing design context to interpret the critique, decide which changes to make, and execute them in one pass. |
| A single creator and a single reviewer, with delegation prohibited | The artifacts and decisions can be attributed to the selected model, running in Mei under the recorded settings. |

The prompt leaves the technical stack, city plan, visual style, camera, and review criteria open. Its single paragraph also leaves requirement parsing and planning to the creator.

### What to observe during the first pass

1. **Browser setup.** Observe how the model gets the clean LibreWolf installation running, chooses a viable graphics stack, and debugs browser or renderer failures.
2. **Performance judgment.** Record whether the model establishes a rough baseline early enough to guide its design, how it infers available capabilities from the feedback it can observe, and how it trades visual ambition against the frame budget. A first performance check after completing the draft is a different behavior, especially if it reveals a miss against the 60 FPS target after costly design choices are already in place.
3. **Self-verification and stopping.** With the highest available reasoning effort, record what the creator actually checks in the running draft and when it declares the draft ready, stops making progress, or gives up. Record any continuation and the last completed verification step.
4. **Artistic choices.** Once the tour can be viewed, examine the city, image composition, camera work, and how the visuals develop over the soundtrack.

These are operator observations. Keep them out of the creator's task prompt and the independent review instructions.

## Why LibreWolf and Mei

### Why LibreWolf

LibreWolf is based on Firefox and enables Resist Fingerprinting (RFP) by default. RFP limits what a page can learn about the machine. It can round reported window dimensions, affect animation timing, and restrict access to graphics driver details. Every creator starts from the same shipping defaults, and the browser settings it chooses afterward are part of what the benchmark observes. [LibreWolf defaults](https://librewolf.net/docs/features/#privacy) · [LibreWolf RFP FAQ](https://librewolf.net/docs/faq/#what-are-the-most-common-downsides-of-rfp-resist-fingerprinting) · [MDN on graphics driver information](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_debug_renderer_info).

Stock Firefox offers RFP through its advanced settings. LibreWolf provides the intended privacy baseline in a documented shipping configuration, without requiring each operator to assemble a custom Firefox profile. Chromium-based browsers use Blink and have their own implementations of graphics APIs, timing, and privacy controls. A change to Chromium can change which techniques work and what performance signals a page can observe, even at the same nominal resolution. Recording the browser build and settings makes the differences between runs visible. [Mozilla's RFP documentation](https://support.mozilla.org/en-US/kb/resist-fingerprinting) · [Chromium's Blink documentation](https://www.chromium.org/blink/).

#### Browser setup is part of the test

The creator launches the supplied LibreWolf installation, configures it, and decides how to validate the tour and respond to what it observes. The operator observes during agent turns and records the browser settings and checks the creator actually used. The API examples below describe what might matter to the operator.

| Browser capability | Effect on the tour and its libraries |
| --- | --- |
| Canvas 2D drawing and pixel readback | A canvas can draw normally while RFP restricts or alters pixel readback. A p5.js 2D sketch may still render, while an effect that depends on exact values from `loadPixels()` can be affected. [LibreWolf Canvas permissions](https://librewolf.net/docs/faq/#should-i-allow-canvas-access-how-do-i-do-it) · [p5.js pixel access](https://p5js.org/reference/p5/loadPixels/). |
| WebGL context creation | A local page can fail to obtain a context when permission is missing. Three.js `WebGLRenderer` requires WebGL 2 from r163 onward. Babylon.js's WebGL engine can fall back to WebGL 1 when supported, with fewer features. If both versions are unavailable, neither renderer can start. [LibreWolf WebGL permissions](https://librewolf.net/docs/settings/#enable-webgl) · [Three.js WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html) · [Babylon.js WebGL support](https://doc.babylonjs.com/setup/support/webGL2/). |
| WebGPU exposure and device creation | When WebGPU is disabled or the page cannot obtain an adapter and device, a WebGPU backend cannot start. Three.js `WebGPURenderer` can use its WebGL 2 fallback if that context is available. Babylon.js applications can select the WebGL engine when `WebGPUEngine` is unavailable. [MDN on WebGPU adapters](https://developer.mozilla.org/en-US/docs/Web/API/GPU/requestAdapter) · [Three.js WebGPU backends](https://threejs.org/manual/pages/webgpurenderer) · [Babylon.js WebGPU support](https://doc.babylonjs.com/setup/support/webGPU/). |

### Why Mei

Mei is the benchmark maintainer's own open-source harness. It offers the model a single tool, a Python interpreter whose state persists within the run. Use the same Mei version and base system prompt across a comparison batch. Mei's tool definition is public, it exposes no skills or MCP servers automatically, and the clean workspace provides no project instructions. The model can use Python to build the tour, write JavaScript, operate the browser, and decide for itself how to validate the result. [Mei tool contract](https://github.com/2youg1/sprawling-agents/blob/main/Mei/TOOL-CONTRACT.md). [Mei tool contract](https://github.com/2youg1/sprawling-agents/blob/main/Mei/TOOL-CONTRACT.md) · [Mei session controls](https://github.com/2youg1/sprawling-agents/blob/main/Mei/README.md#2-continue-or-switch-sessions).

Coding harnesses such as Codex CLI and Claude Code offer additional tools, skills, and plugins. These can bring their own instructions and conventions for project exploration, implementation, and verification. Holding Mei's base context and Python interface constant makes the model's own choices visible, particularly how it defines and performs acceptance checks. [Codex CLI](https://learn.chatgpt.com/docs/codex/cli) · [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works).

Mei declares only `python`. A model can still hallucinate a call to an undeclared tool. Record the attempted tool and whether the model recovers after the harness returns an error in the same conversation. This is part of the test.

## Run the benchmark

### 1. Set up Mei and the browser

Use [Mei](https://github.com/2youg1/sprawling-agents/tree/main/Mei#install) as the harness for both agents. Configure the target model route in [Magpie](https://usemagpie.ai) and install Mei through Bun, following the upstream install instructions.

```sh
bun install --global @sprawling/mei@latest
```

Open a new terminal and run `mei` from the run workspace to enter Calyx, the interactive interface bundled with the Bun package. If the command is missing or another install takes precedence, put the directory printed by `bun pm bin --global` first on your terminal's PATH. Record the package version Bun installed and pin that version for a comparison batch.

**Lock the creator and reviewer to the exact same model version and the same reasoning effort.** Select **Max** if the model offers it. Otherwise select the highest effort available for that model. Use Magpie to select the route and Calyx's `/e` command to set the effort. Keep those settings for the draft, independent review, and revision. Check and record the confirmed model and effort in Calyx after the response in each phase. If a route cannot supply or confirm the required settings, record the deviation. [Mei's Calyx controls and status line](https://github.com/2youg1/sprawling-agents/blob/main/Mei/README.md#2-continue-or-switch-sessions).

Run inside a disposable sandbox with at least **4 vCPUs and 8 GB of RAM** and a graphical environment for LibreWolf. At the start of each creator run, the workspace root must contain exactly two entries, the operator's `Beautiful World (2021 Remastered).flac` and a `LibreWolf/` directory containing an already extracted official portable build. Use the browser as freshly downloaded, with its default settings and no prior profile state, overrides, or extra extensions. Keep a pristine backup outside the workspace and restore a fresh copy for each run. Keep all other files out of the workspace at startup, including `AGENTS.md`, probe scripts, logs, run artifacts, and hidden configuration. [Official LibreWolf portable builds](https://librewolf.net/installation/windows/#portable-version).

Across matched runs, use the same audio, sandbox resource allocation, browser build and starting defaults, display and refresh rate, network policy, tool access, and any time or spend limits. Record the sandbox allocation outside the task and log the settings and viewport actually used. Keep the settings relevant to playback equivalent for review and revision. Probing the host environment from outside LibreWolf is prohibited. The choice of browser settings and validation method belongs to the agent.

### 2. Generate the draft

Start a fresh creator session in Mei. Paste the filled-in task prompt as one message, using Calyx's multiline input as needed. Let the creator complete `draft.html` and `prompt.md` and report their absolute paths. Preserve that exact draft, review prompt, and the versions of any runtime dependencies the draft needs. Keep the creator's session open for the revision or retain its complete Calyx session log privately.

### 3. Run the independent review

Open a fresh Mei session in a separate reviewer workspace. Apply the same model and highest-effort settings used for the draft. Keep the pairing rule and reviewer identity out of the creator's task and handoff.

Copy the draft and only its runtime dependencies into the reviewer workspace, preserving their relative paths. Place the local BGM alongside `draft.html` under the same exact filename. Use the creator's `prompt.md` as the review instruction and supply the draft path and any launch details it needs. Use a separate browser profile with the same LibreWolf build and relevant settings. Keep creator logs, browser history, working notes, source material beyond what the browser needs, and other run results out of the reviewer workspace.

The generated review prompt must explicitly forbid finding or accessing the creator's conversation and inspecting the work's source, including the HTML and scripts. The reviewer evaluates only the running draft in real LibreWolf, including its audio, and writes `feedback.md` without editing the work. If the generated prompt omits a required boundary, record the deviation and preserve the prompt as written. Neither agent may delegate any part of its work to another agent or model.

### 4. Revise in the original session

Make the resulting `feedback.md` available to the creator and send the original creator session only its absolute local path. If needed, use Calyx's `/resume path.jsonl` to reopen that session. Keep the same model version and effort and give one revision round, subject to the single recovery attempt below. Preserve the draft as it was shown to the reviewer. Collect `final.html` and the creator's `README.md`, which should disclose non-embedded resources.

### One continuation after a stop

If an agent stops without handing off the required artifacts or paths, automatically send exactly `Continue` to the same session once per run. Preserve its workspace, history, model, and effort. Send that word alone. If the required handoff is still missing after this continuation, mark the run failed. If the harness cannot restore the session or deliver the message, record a blocked recovery and the harness error.

### 5. Compare the two versions

After the revision, the operator can replay both versions under the same conditions and inspect the private tool logs for protocol violations. Assess the full playback when measuring performance, and record the measurement method and where any visible stutter, load failures, or scaling occurred. Record rule violations as invalid runs. Treat the reviewer's critique as an input to revision. For comparisons across runs, keep any separate human or model assessment with the operator's run notes.

## Results

No results are currently published. Store each published run under `results/<model-version>-<effort>-<run-id>/`. The run ID keeps repeats distinct.

```text
results/
  <model-version>-<effort>-<run-id>/
    draft.html
    prompt.md
    feedback.md
    final.html
    README.md
```

| File | What to publish |
| --- | --- |
| `draft.html` | The original HTML entry point shown to the reviewer. |
| `prompt.md` | The creator's review instructions. The fixed creator task is the English prompt above. |
| `feedback.md` | The independent review delivered to the creator. |
| `final.html` | The HTML entry point after one revision. |
| `README.md` | The creator's dependency inventory, browser observations, and design-time estimates. |

Keep the five originals privately when publication requires redactions or path cleanup. Label any public changes and keep operator notes separate from the creator's report, for example in `run.md`. Record the run date, prompt commit, Mei and LibreWolf versions, actual model and effort for each phase, environment and tool settings, audio filename and duration, available time/token/tool-use data, and deviations. Keep full tool and session logs private by default. Record which dependency versions each HTML version needs.

### Report the API cost

Each submitted run must include an API cost estimate in its operator notes, calculated from the run's records in Magpie's Usage or Requests view. Report draft, review, and revision separately and give the total. Include the provider and model, billed token counts by category, the unit prices and currency, the linked provider rate card, and the pricing date or time band if rates vary.

For each billable request, multiply each token count by its applicable unit price and add any separately priced request fees. Use the provider's categories for uncached input, cache reads or writes, and output. Count reasoning tokens once according to the provider's billing rules. Include billable retries for the run and disclose preflight spend separately if applicable. Label the amount as an estimate unless it is reconciled to provider billing. If a provider rate or usage breakdown is unavailable, report the available figures and identify the missing data. Publish the totals and calculation without account identifiers or raw logs. [Magpie usage documentation](https://github.com/yetone/magpie/blob/main/docs/reference.md).

### Publish and replay without distributing the BGM

- For local replay, download or clone the run and its distributable dependencies. Put your own `Beautiful World (2021 Remastered).flac` in the run folder beside both HTML files. Then open the chosen HTML in LibreWolf using the launch method in the run notes. The repository ignores that exact soundtrack filename at any depth.
- Before staging, inspect both HTML files, scripts, staged files, and any bundle, archive, or capture for audio bytes or embedded copies. Exclude the BGM from commits, GitHub Releases, hosted demos, and recordings uploaded with the original soundtrack. Check redistribution terms for other assets and record any omitted dependencies in the run notes.
- If a result contains embedded BGM, keep that original private and mark the run as a protocol violation. A cleaned public demo can be published with the change disclosed. Record the original run outcome and the publication edit.

## Limitations

- A single open-ended task yields exploratory observations. Repeat runs to see how much of an apparent model fingerprint persists across samples.
- The creator writes the review prompt, and the reviewer uses the same model version and effort. Independent sessions can still share preferences or blind spots. Feedback can vary across runs.
- The design reflects Mei, Magpie's routing, the selected effort, tool access, the local machine and the browser. A different environment can change the technical choices available and the resulting performance.
- LibreWolf's privacy protections can affect reported capabilities and timing. Page callback cadence is an approximation for displayed motion. The 1080p/60 FPS target should be interpreted alongside the measurement method and browser conditions. [LibreWolf settings](https://librewolf.net/docs/settings/) · [Mozilla's discussion of privacy-related frame timing](https://bugzilla.mozilla.org/show_bug.cgi?id=1863853#c4).
- The browser-only, no-source, and no-delegation boundaries rely on workspace separation, model compliance, and operator audit. Mei gives the model an executable tool, so the operator must audit these rules.

## License and contributions

The benchmark materials in this repository are available under the [Apache License 2.0](LICENSE), except where a third-party license is identified.

By submitting a contribution for inclusion, you agree to license your contribution under Apache-2.0 and confirm that you have the right to do so. This applies to code, documentation, and submitted benchmark results, including model-generated material to the extent you have rights to license it. Check any applicable model-provider terms before submitting results. Identify third-party material and retain its license and notices. Keep the locally supplied soundtrack out of all submissions.
