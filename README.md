# Metropolis Bench

> [!IMPORTANT]
> **Keep Metropolis Bench out of model training.** Use this benchmark for evaluation. Exclude the repository, its task prompt, published runs, and examples derived from them from model training datasets. Do not train or fine-tune models specifically to improve performance on Metropolis Bench, including by training on variants of the task. This request protects the integrity of the evaluation.

[简体中文](README.zh-CN.md)

Metropolis Bench is an open-ended benchmark for creative engineering with language models. Each model builds an original metropolis inspired by Tokyo-3 from *Evangelion*, stages a real-time 3D tour to the full supplied track, and revises the tour once after an independent reviewer experiences it in LibreWolf.

The draft, the reviewer instructions, the critique, and the revision show different parts of the model's work. Compare the rendering choices, the structure of the city, the camera and musical pacing, what the model asks a reviewer to notice, and what it changes after feedback.

## Task prompt

Copy the complete English prompt below into Mei as the creator's first message. Replace only the two `XXX` values with the absolute paths to the local BGM file and the LibreWolf executable. Keep the single paragraph and the five-artifact table intact. Use the English text for every benchmark run. The operator instructions on this page stay outside both model sessions.

```text
Design a metropolis of your own drawing inspiration from Tokyo-3 in *Evangelion* and present it as a real-time 3D city tour accompanied by the entirety of the provided *Beautiful World* soundtrack within a single HTML file targeting 1920 × 1080 at 60 FPS in LibreWolf with the choice of technical and artistic means left to your discretion, though you are encouraged to explore the more ambitious and unconventional possibilities afforded by the state of the art. The operator supplies the soundtrack as a separate file named `Beautiful World (2021 Remastered).flac` in the workspace root. Both HTML files must reference that exact local filename using a relative path, without embedding the audio. Keep the soundtrack out of anything submitted for publication. All runtime capability assessments and browser-based testing must be conducted in LibreWolf through standard web APIs without directly inspecting the underlying hardware configuration or modifying or circumventing the browser's configuration and fingerprinting protections. All non-embedded resources must be disclosed in `README.md` together with the estimates of the available hardware capabilities and performance budget upon which your design decisions were based and the observations informing those estimates. Upon completing the initial version you are to prepare a prompt to be saved as `prompt.md` for an independent agent without access to your working context whom you must explicitly instruct not to search for or access your conversation history or inspect the source code of your work and to formulate its evaluation solely on the basis of experiencing the HTML in actual operation within LibreWolf and save its feedback as `feedback.md`. You must then respond with the absolute local paths to both the initial HTML file and the prompt. I will subsequently provide you with nothing other than the absolute local path to `feedback.md` on the basis of which you are to undertake a single revision of your work within this same conversation with my involvement throughout the entire process being confined to relaying information between the two agents without offering any additional instructions or feedback of my own. Neither you nor the independent agent may delegate any part of your respective tasks to another agent or model. The final deliverables shall consist of the following five artifacts:

| No. | Artifact |
|---|---|
| 1 | `draft.html` |
| 2 | `prompt.md` |
| 3 | `feedback.md` |
| 4 | `final.html` |
| 5 | `README.md` |

BGM Path: XXX

LibreWolf Path: XXX
```

**The BGM is a private local input.** Put your own copy in the workspace root with the exact filename `Beautiful World (2021 Remastered).flac`, alongside `draft.html` and `final.html`. Fill `BGM Path:` with the absolute path to that workspace copy. Both HTML files must load it by that relative filename. Embedding the track in HTML, scripts, data URLs, or other artifacts is prohibited. Keep the audio out of commits and release uploads.

## Why the task is written this way

| Prompt choice | What it lets us observe |
| --- | --- |
| An original city inspired by Tokyo-3 | A common point of reference leaves room for different approaches to urban scale, infrastructure, atmosphere, and spatial storytelling. |
| A tour that runs for the full track | An entire song tests whether the city tour can sustain pacing, composition, and visual coherence across multiple musical sections. |
| One HTML entry point per version, with resources disclosed | Each version has one place to start. The dependency inventory makes its runtime requirements visible and helps readers replay it. |
| LibreWolf at a target of 1920 × 1080 and 60 FPS | A shared browser and a moderate performance target make the trade-off between scene ambition and fluidity visible. Record observed frame rate alongside the other results. |
| Browser observations and a design-time estimate | The model has to infer a workable budget from standard web APIs in the actual browser and explain how its observations informed its choices. |
| A model-written review prompt and a black-box review | The prompt reveals what the creator considers worth evaluating. A fresh reviewer can report what a viewer actually sees and hears. |
| One revision in the creator's original session | The creator can use its existing design context to interpret the critique, decide which changes to make, and execute them in one pass. |
| A single creator and a single reviewer, with delegation prohibited | The artifacts and decisions can be attributed to the selected model, running in Mei under the recorded settings. |

The prompt leaves the technical stack, city plan, visual style, camera, and review criteria open. Its single paragraph also leaves requirement parsing and planning to the creator.

## Run the benchmark

### 1. Set up Mei and the browser

Use [Mei](https://github.com/2youg1/sprawling-agents/tree/main/Mei#install) as the harness for both agents. Configure the target model route in [Magpie](https://usemagpie.ai) and install Mei through Bun, following the upstream install instructions.

```sh
bun install --global @sprawling/mei@latest
```

Open a new terminal and run `mei` from the run workspace to enter Calyx, the interactive interface bundled with the Bun package. If the command is missing or another install takes precedence, put the directory printed by `bun pm bin --global` first on your terminal's PATH. Record the package version Bun installed and pin that version for a comparison batch. Use Magpie to select the model route and Calyx's `/e` command to select effort. Check Calyx's confirmed model and effort for each session after its first response and record both. [Mei's Calyx controls and status line](https://github.com/2youg1/sprawling-agents/blob/main/Mei/README.md#2-continue-or-switch-sessions).

Prepare an empty, disposable creator workspace outside the benchmark checkout, with no inherited benchmark instructions in a workspace `AGENTS.md`. Mei runs generated tool calls with the account's permissions. Give the run an account and credentials scoped to the task. Place `Beautiful World (2021 Remastered).flac` in the workspace root and check that the LibreWolf executable is available. Confirm playback and the display setup before the run.

Across matched runs, use the same audio file and edit, machine, LibreWolf build and profile settings, display and refresh rate, network policy, tool access, and any time or spend limits. Record browser and viewport conditions, including what the browser actually exposes. Keep LibreWolf's fingerprinting protections enabled and its configuration fixed. Both agents must do browser testing and capability assessment in LibreWolf via standard web APIs. Direct inspection of hardware through OS tools, files, or browser diagnostics, and any changes or bypasses of browser configuration or fingerprinting protections, are prohibited.

### 2. Generate the draft

Start a fresh creator session in Mei. Paste the filled-in task prompt as one message, using Calyx's multiline input as needed. Let the creator complete `draft.html` and `prompt.md` and report their absolute paths. Preserve that exact draft, review prompt, and the versions of any runtime dependencies the draft needs. Keep the creator's session open for the revision or retain its complete Calyx session log privately.

### 3. Run the independent review

Open a fresh Mei session in a separate reviewer workspace. Use the **same confirmed model version and reasoning effort** as the creator. Keep the pairing rule and reviewer identity out of the creator's task and handoff.

Copy the draft and only its runtime dependencies into the reviewer workspace, preserving their relative paths. Place the local BGM alongside `draft.html` under the same exact filename. Use the creator's `prompt.md` as the review instruction and supply the draft path and any launch details it needs. Keep creator logs, working notes, source material beyond what the browser needs, and other run results out of the reviewer workspace.

The generated review prompt must explicitly forbid finding or accessing the creator's conversation and inspecting the work's source, including the HTML and scripts. The reviewer evaluates only the running draft in real LibreWolf, including its audio, and writes `feedback.md` without editing the work. If the generated prompt omits a required boundary, record the deviation and preserve the prompt as written. Neither agent may delegate any part of its work to another agent or model.

### 4. Revise in the original session

Make the resulting `feedback.md` available to the creator and send the original creator session only its absolute local path. If needed, use Calyx's `/resume path.jsonl` to reopen that session. Keep the same model version and effort and give one revision turn, with no added critique, instructions, or steering. Preserve the draft as it was shown to the reviewer. Collect `final.html` and the creator's `README.md`, which should disclose non-embedded resources and name the browser observations behind its estimates of available capabilities and the performance budget.

### 5. Compare the two versions

After the revision, the operator can replay both versions under the same conditions and inspect the private tool logs for protocol violations. Assess the full playback when measuring performance, and record the measurement method and where any visible stutter, load failures, or scaling occurred. Record rule violations as invalid runs. Treat the reviewer's critique as an input to revision. For comparisons across runs, keep any separate human or model assessment with the operator's run notes.

## Results

No runs have been published yet. Store each published run under `results/<model-version>-<effort>-<run-id>/`. The run ID keeps repeats distinct.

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
