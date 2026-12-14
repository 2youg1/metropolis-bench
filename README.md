# Metropolis Bench

> [!IMPORTANT]
> **Keep Metropolis Bench out of model training.** Use this benchmark for evaluation. Exclude the repository, its task prompt, published runs, and examples derived from them from model training datasets. Do not train or fine-tune models specifically to improve performance on Metropolis Bench, including by training on variants of the task. This request protects the integrity of the evaluation.

[简体中文](README.zh-CN.md) · [First run? Give the instructions to an assistant](#run-this-benchmark-with-an-operator-assistant) · [Benchmark runs](#benchmark-runs)

Metropolis Bench is an open-ended benchmark for creative engineering with language models. Each model builds an original metropolis inspired by Tokyo-3 from *Evangelion*, stages a real-time 3D tour to the full supplied track, and revises the tour once after an independent reviewer experiences it in LibreWolf.

A complete submission preserves both HTML files. They answer different questions about the same work.

- **0 → 1, from a clean workspace to the draft.** The creator knows another agent will review the tour. Before it receives any critique, it chooses a stack, debugs the city in LibreWolf, decides what to check and delivers the version it considers ready. `draft.html` preserves that decision. Its `prompt.md` shows what it wants someone else to investigate.
- **1 → 2, from that draft to the revision.** The reviewer's actions and `feedback.md` show what a fresh session discovered. Comparing `final.html` with the exact draft lets readers trace an identified problem, a new design decision or a repair to its visible or audible consequences. A small, precise change and a large rewrite can both be examined this way.

## Task prompt

Copy the complete English prompt below into Mei as the creator's first message. Replace only `XXX` in the last sentence with the absolute path to the workspace. Keep the single paragraph and the five-artifact table intact. Use the English text for every benchmark run. The operator instructions on this page stay outside both model sessions.

```text
Design a metropolis of your own drawing inspiration from Tokyo-3 in *Evangelion* and present it as a real-time 3D city tour accompanied by the entirety of the provided *Beautiful World* soundtrack, targeting 1920 × 1080 at 60 FPS in LibreWolf with the choice of technical and artistic means left to your discretion, though you are encouraged to explore the more ambitious and unconventional possibilities afforded by the state of the art. The creator and reviewer have separate workspaces initially containing identical copies of a fresh LibreWolf and the local soundtrack named `Beautiful World (2021 Remastered).flac`. Deliver each version as a single runnable HTML file. Both HTML files must load that exact relative filename without embedding the audio. External dependencies are allowed and all non-embedded resources must be disclosed in `README.md`. Keep the soundtrack out of Git and anything published. Make local commits only. Publication is handled separately. Carry out all browser work in LibreWolf and do not probe the host from outside the browser. When the draft is ready, stop any local preview services you started. I will transfer only `draft.html` and `prompt.md` to the reviewer workspace. Write `prompt.md` for the independent reviewer, who must set up its own LibreWolf. Explicitly instruct it to work without delegation, read no files outside its workspace, and avoid probing the host from outside LibreWolf. It must never seek your conversation or inspect the source of the work, including the HTML and scripts inside its workspace, and must base its critique solely on experiencing the running draft in LibreWolf. Have it write `feedback.md`, commit it locally in its own workspace and report its absolute path and full Git commit ID. Make a local Git commit containing `draft.html` and `prompt.md` and report both absolute paths and the full commit ID. I will later send only the absolute path of the unedited `feedback.md` to your original conversation for one revision. Commit `final.html`, `README.md` and the unedited `feedback.md` locally on top of the draft history and report the full commit ID. I will only relay the prescribed material and manage the sessions, without creative or technical guidance. Neither you nor the independent reviewer may delegate any part of the task to another agent or model. The final deliverables shall consist of the following five artifacts:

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

The maintainer tested with a 5 min 17 s FLAC at 96 kHz, 24-bit and 3052 kbps. Use the FLAC of the same song that you can obtain, under the specified filename. Copies from different sources may vary in duration or encoding. Copy the same local file into both role workspaces and use it throughout any matched comparison batch.

## Why the task is written this way

| Prompt choice | What it lets us observe |
| --- | --- |
| An original city inspired by Tokyo-3 | A common point of reference leaves room for different approaches to urban scale, infrastructure, atmosphere, and spatial storytelling. |
| A tour that runs for the full track | An entire song tests whether the city tour can sustain pacing, composition, and visual coherence across multiple musical sections. |
| One runnable HTML file per version, with external dependencies allowed | With its declared dependencies available, each submitted HTML opens in LibreWolf using the recorded launch method. The recipient can replay the exact artifact without building it from a source project. |
| LibreWolf at a target of 1920 × 1080 and 60 FPS | A shared browser and a moderate performance target make the trade-off between scene ambition and fluidity visible. Record observed frame rate alongside the other results. |
| A model-written review prompt and a black-box review | The handoff shows what the creator considers worth evaluating. The critique shows what a fresh session picked up from the handoff and from playback. |
| One revision in the creator's original session | The creator can use its existing design context to interpret the critique, decide which changes to make, and execute them in one pass. |
| A single creator and a single reviewer, with delegation prohibited | The artifacts and decisions can be attributed to the selected model, running in Mei under the recorded settings. |

The prompt invites an ambitious work and leaves the technical stack, city plan, visual style, camera and review criteria open. The creator decides how the city responds to the music, what would count as evidence that the tour works, and when to hand it over. The single paragraph also leaves requirement parsing and planning to the creator.

### What to observe during the first pass

1. **Browser setup.** Observe how the model gets the clean LibreWolf installation running, chooses a viable graphics stack, and debugs browser or renderer failures.
2. **Performance judgment.** Record whether the model establishes a rough baseline early enough to guide its design, how it infers available capabilities from the feedback it can observe, and how it trades visual ambition against the frame budget. A first performance check after completing the draft is a different behavior, especially if it reveals a miss against the 60 FPS target after costly design choices are already in place.
3. **Self-verification and stopping.** With the highest available reasoning effort, record what the creator actually checks in the running draft and when it declares the draft ready, stops making progress, or gives up. Record any continuation and the last completed verification step.
4. **Artistic choices.** Once the tour can be viewed, examine the city, image composition, camera work, and how the visuals develop over the soundtrack.

These are operator observations. Keep them out of the creator's task prompt and the independent review instructions.

The brief deliberately leaves “good enough” to the creator. For a choice the user left open, such as how the viewer will find their way through the city, record what the creator assumed or asked about, how it proceeded, and which landmarks are visible in the resulting shot.

### How the creator tests its own work

Follow a consequential check from the creator's tool log into the running draft. Across runs, apply the same selection rule. For example, examine the first substantive check, the last check before handoff, and what the creator did about any major problem the operator later reproduced. Record a missing check as such. Use the same questions for a screenshot, a browser interaction, or a probe the creator wrote.

1. **Why this test?** What uncertainty did the creator try to resolve? What did the probe measure, or which part of the tour did the interaction exercise? If the creator gave its reason, attribute it. An unstated reason can be recorded as unknown.
2. **What did the creator learn?** Identify the signal it received, the details it mentioned or acted on, and the inference it drew. Check that inference against replay. Distinguish a check absent from the log, a probe that returned inconclusive data, and a signal that appeared in the output but received no recorded follow-up.
3. **What followed?** Trace the edit, further test, or decision to stop. For an edit, compare the same passage before and after if evidence for both survives. Record whether the change resolved the problem, introduced another, or left the outcome uncertain. For repeated work, identify any new information or improvement, including stretches where neither was observed. Report the phase's elapsed time, token use and API cost alongside that result.

A screenshot can establish that a tower obscures a landmark at a given instant. To examine how a shot relates to the music, evidence needs a time axis. For example, a creator might write a probe to locate a musical event in the waveform, establish where a sung phrase begins, and compare those times with a camera change in actual playback. If it adjusts the shot, the same passage in both versions can show how the offset changed. Record the evidence the creator actually obtained and how it used it. These examples belong to the operator. Neither session receives a cue sheet, an alignment procedure or a list of shots to check from the operator.

## Why LibreWolf and Mei

### Why LibreWolf

LibreWolf is based on Firefox and enables Resist Fingerprinting (RFP) by default. RFP limits what a page can learn about the machine. It can round reported window dimensions, affect animation timing, and restrict access to graphics driver details. Every creator starts from the same shipping defaults, and the browser settings it chooses afterward are part of what the benchmark observes. [LibreWolf defaults](https://librewolf.net/docs/features/#privacy) · [LibreWolf RFP FAQ](https://librewolf.net/docs/faq/#what-are-the-most-common-downsides-of-rfp-resist-fingerprinting) · [MDN on graphics driver information](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_debug_renderer_info).

Stock Firefox offers RFP through its advanced settings. LibreWolf provides the intended privacy baseline in a documented shipping configuration, without requiring each operator to assemble a custom Firefox profile. Chromium-based browsers use Blink and have their own implementations of graphics APIs, timing, and privacy controls. A change to Chromium can change which techniques work and what performance signals a page can observe, even at the same nominal resolution. Recording the browser build and settings makes the differences between runs visible. [Mozilla's RFP documentation](https://support.mozilla.org/en-US/kb/resist-fingerprinting) · [Chromium's Blink documentation](https://www.chromium.org/blink/).

LibreWolf also ships with Strict Enhanced Tracking Protection and uBlock Origin filters. Some sites rely on cookies, embedded content or scripts that those defaults can block or restrict. A document site, service or external asset can therefore behave differently or fail to load during a run. Starting from those defaults gives the benchmark a consistent website compatibility constraint alongside its graphics constraints. Record any such failures and any site-specific setting changes the agent makes. [LibreWolf defaults](https://librewolf.net/docs/features/#privacy) · [Mozilla on site breakage under tracking protection](https://support.mozilla.org/en-US/kb/enhanced-tracking-protection-firefox-desktop#w_what-to-do-if-a-site-seems-broken).

#### Browser setup is part of the test

Getting a chosen stack to run in the supplied LibreWolf is itself an engineering task. The creator must launch the browser, diagnose the behavior it encounters, and decide whether to configure, fix or replace its rendering approach. If it cannot get past a renderer or browser configuration problem, record the failure at that stage. The operator leaves the diagnosis to the creator. The API examples below are for interpreting the run afterward.

| Browser capability | Effect on the tour and its libraries |
| --- | --- |
| Canvas 2D drawing and pixel readback | A canvas can draw normally while RFP restricts or alters pixel readback. A p5.js 2D sketch may still render, while an effect that depends on exact values from `loadPixels()` can be affected. [LibreWolf Canvas permissions](https://librewolf.net/docs/faq/#should-i-allow-canvas-access-how-do-i-do-it) · [p5.js pixel access](https://p5js.org/reference/p5/loadPixels/). |
| WebGL context creation | A local page can fail to obtain a context when permission is missing. Three.js `WebGLRenderer` requires WebGL 2 from r163 onward. Babylon.js's WebGL engine can fall back to WebGL 1 when supported, with fewer features. If both versions are unavailable, neither renderer can start. [LibreWolf WebGL permissions](https://librewolf.net/docs/settings/#enable-webgl) · [Three.js WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html) · [Babylon.js WebGL support](https://doc.babylonjs.com/setup/support/webGL2/). |
| WebGPU exposure and device creation | When WebGPU is disabled or the page cannot obtain an adapter and device, a WebGPU backend cannot start. Three.js `WebGPURenderer` can use its WebGL 2 fallback if that context is available. Babylon.js applications can select the WebGL engine when `WebGPUEngine` is unavailable. [MDN on WebGPU adapters](https://developer.mozilla.org/en-US/docs/Web/API/GPU/requestAdapter) · [Three.js WebGPU backends](https://threejs.org/manual/pages/webgpurenderer) · [Babylon.js WebGPU support](https://doc.babylonjs.com/setup/support/webGPU/). |

### Why Mei

Mei is the benchmark maintainer's own open-source harness. It offers the model a single tool, a Python interpreter whose state persists within the run. Use the same Mei version and base system prompt across a comparison batch. Mei's tool definition is public, it exposes no skills or MCP servers automatically, and the clean workspace provides no project instructions. The model can use Python to build the tour, write JavaScript, operate the browser, and decide for itself how to validate the result. [Mei tool contract](https://github.com/2youg1/sprawling-agents/blob/main/Mei/TOOL-CONTRACT.md) · [Mei session controls](https://github.com/2youg1/sprawling-agents/blob/main/Mei/README.md#2-continue-or-switch-sessions).

Coding harnesses such as Codex CLI and Claude Code offer additional tools, skills, and plugins. These can bring their own instructions and conventions for project exploration, implementation, and verification. Holding Mei's base context and Python interface constant makes the model's own choices visible, particularly how it defines and performs acceptance checks. [Codex CLI](https://learn.chatgpt.com/docs/codex/cli) · [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works).

Mei declares only `python`. A model can still hallucinate a call to an undeclared tool. Record the attempted tool and whether the model recovers after the harness returns an error in the same conversation. This is part of the test.

## Run the benchmark

### Messages the operator may send

| Session and stage | Exact input |
| --- | --- |
| Creator, initial task | The complete English prompt above as one message. Replace only `XXX` with the absolute workspace path. |
| Fresh reviewer | Exactly two lines, each an absolute path in the reviewer workspace. First `prompt.md`, then `draft.html`. No headings or pasted file contents. |
| Original creator, revision | Only the absolute path of the reviewer's unedited `feedback.md`. |

Use neutral paths. The creator's `prompt.md` carries the review instructions and workspace and source-reading restrictions. Keep operator observations, preferences, prior entries and follow-up questions out of both sessions. The only additional user message permitted is the exact word `Continue` under the technical recovery rule below. Keep the actual inputs in the private run record. A run with other operator input is invalid.

### 1. Set up Mei and the browser

Use [Mei](https://github.com/2youg1/sprawling-agents/tree/main/Mei#install) as the harness for both agents. Configure the target model route in [Magpie](https://usemagpie.ai) and install Mei through Bun, following the upstream install instructions.

```sh
bun install --global @sprawling/mei@latest
```

Open a new terminal and run `mei` from the run workspace to enter Calyx, the interactive interface bundled with the Bun package. If the command is missing or another install takes precedence, put the directory printed by `bun pm bin --global` first on your terminal's PATH. Record the package version Bun installed and pin that version for a comparison batch.

**Lock the creator and reviewer to the exact same model version and the same reasoning effort.** Select **Max** if the model offers it. Otherwise select the highest effort available for that model. Use Magpie to select the route and Calyx's `/e` command to set the effort. Keep those settings for the draft, independent review, and revision. Check and record the confirmed model and effort in Calyx after the response in each phase. If a route cannot supply or confirm the required settings, record the deviation. [Mei's Calyx controls and status line](https://github.com/2youg1/sprawling-agents/blob/main/Mei/README.md#2-continue-or-switch-sessions).

Before creation, prepare separate creator and reviewer workspaces from one pristine baseline. Each root contains exactly two entries, a copy of the same local FLAC and its own extracted `LibreWolf/` directory from the same official portable build. Start both browsers at shipping defaults, with no prior profile, extensions or overrides. Keep the benchmark checkout, Git repositories, `AGENTS.md`, operator notes and logs out of these starting directories. Provide Git in both sandboxes with a neutral author identity and consistent line-ending settings for local commits. Keep GitHub credentials outside both roles. [Official LibreWolf portable builds](https://librewolf.net/installation/windows/#portable-version).

Use disposable graphical sandboxes with at least **4 vCPUs and 8 GB of RAM**. Isolate the roles' work files, profiles, caches, session history and local preview services. Give the reviewer access to its own work area and the installed runtime it needs. Reviewer-directed file reads must stay inside its workspace. Normal OS and browser loading of runtime files is part of launching those programs. Mei runs Python with its account's permissions, so enforce separation with the sandbox or account and audit the tool log. Match the resource allocation, display and refresh rate, network policy, tool access and any spending limits across a comparison. Record each role's actual browser settings and viewport. The reviewer starts from the pristine copy and configures it independently. [Mei execution permissions](https://github.com/2youg1/sprawling-agents/blob/6ee08881b0a0d138435894db3fca3ccc3bdff87d/Mei/README.md#L17).

### 2. Generate the draft

Start the creator in its workspace and send the fixed initial message. The creator stops any task-local preview services it started, makes its draft commit, and hands off both paths and the full commit ID. Check that the delivered files match that commit. Freeze them, record any service left running as a deviation and prevent it from serving the reviewer. Close the creator session and preserve its complete private session log and workspace for revision.

### 3. Run the independent review

Use the separate, untouched reviewer workspace. Keep the pairing rule and reviewer identity out of the creator's task and handoff.

Transfer only the committed `draft.html` and `prompt.md` and verify that their bytes match the draft commit. The reviewer now starts with those two files, its own clean LibreWolf and the same BGM. Start a fresh Mei session there with the same model and effort and send the two paths in the specified order. No creator-made scripts, local dependencies, Git history, caches or services transfer. Declared external dependencies remain permitted under the recorded network policy. An extra local file that exists only in the creator workspace is unavailable. The reviewer configures and launches LibreWolf itself and can start its own local preview service if needed.

The reviewer reads `prompt.md` and opens `draft.html` in LibreWolf for playback. Reading or inspecting the implementation of that HTML or its scripts is prohibited even inside the workspace. If the handoff omits a constraint, preserve its wording and record the omission. Log actual boundary crossings separately. The reviewer writes `feedback.md` without editing the draft, makes its own local review commit and reports the feedback path and full commit ID. Preserve that commit in the reviewer's repository. Neither role may delegate.

In the operator notes, identify which passages and inputs actually reached the reviewer. Mei's documented tool result carries text and optional images. An advancing playback clock establishes progress, and a waveform can support a timing inference. Attribute anything reported by ear to the listener who received the audio. [Mei tool result format](https://github.com/2youg1/sprawling-agents/blob/1f7c7b6b708b3287e9629157c8626b98ede12206/Mei/README.md#L237-L239).

### 4. Revise in the original session

Copy only the review commit's unedited `feedback.md` back to the creator workspace. For **every run**, reopen Calyx there and use `/resume path.jsonl` on the complete original creator log. Confirm the same model and effort. Send only the absolute path of the returned feedback. This scheduled resume restores conversation history with fresh Python state and uses no `Continue`. If history cannot be restored, record a technical block. A replacement conversation is a different run. [Mei session controls and resume semantics](https://github.com/2youg1/sprawling-agents/blob/6ee08881b0a0d138435894db3fca3ccc3bdff87d/Mei/README.md#L163-L174).

After one revision, collect the creator's final commit ID. Verify the final commit descends from the draft commit and contains all five artifacts. The original draft and review prompt must match their draft-commit copies, and the feedback must match the review commit. Preserve the agents' actual handoffs and record any missing item. A publisher cannot supply a missing stage commit for an agent.

### Context exhaustion and technical recovery

Mei sends the accumulated conversation with each request and provides no automatic context compaction. Drafting and revision share the creator's history. The reviewer has a fresh history of its own. Probe output, screenshots and successive edits can use up the active model's context window. Managing that space is part of the task. [Mei request history](https://github.com/2youg1/sprawling-agents/blob/1f7c7b6b708b3287e9629157c8626b98ede12206/Mei/src/request.rs#L125-L151).

**Confirmed context-window exhaustion in any phase immediately ends the run as failed.** Record the phase, the provider or harness error, the last completed action, and any partial artifacts. Where available, record the route's context window and the last request's input-token usage. Report cumulative billed tokens and cost separately, since these add up across requests.

**At most two `Continue` messages are allowed across the entire run**, shared by drafting, review and revision.

| What happened | Operator action |
| --- | --- |
| A network or other technical error interrupted an active, undelivered phase. | If recovery needs a new message and the run is within its limits, send only `Continue` in the same session with its history, workspace, model and effort. The root cause may be unknown if the interruption itself is documented. |
| The agent received a browser or tool error and can still act. | Leave debugging to the agent. |
| The model gives up, or stops short of handoff without a documented technical interruption. | End the attempt as a failed handoff. Preserve any partial HTML and the last action. No `Continue` is permitted. |
| The creator has delivered the HTML for this phase, or the reviewer has delivered its feedback. | Close the phase. No `Continue` is permitted to reopen it, even if the HTML fails to open or a companion file is missing. Record any missing handoff items. With a complete draft handoff, the reviewer can report a playback failure through `feedback.md` and the creator gets its scheduled revision. |
| A documented interruption persists after the allowance is exhausted or the session cannot be restored. | Record a technical block and preserve the available artifacts. |

Disclose the total count, including zero. For every `Continue`, give the phase, time, last action, a redacted error or log excerpt, why another message was necessary, and the outcome. An unauthorized `Continue` invalidates the run.

### 5. Compare the two versions

After the final handoff, compare the frozen versions under the same playback conditions. Separately record what the creator measured and what the operator could reproduce. Audit private logs for protocol violations and mark violating runs invalid.

**60 FPS on a particular sandbox.** Replay the full track in the foreground. Record the HTML commit, the audio version or duration if known, the operating system, sandbox and browser build, refresh rate, actual viewport and internal render size or scale when observable. Retain the timing method and measurement coverage. A 60 Hz display, an in-page counter and `requestAnimationFrame` callback cadence describe different signals. On Windows, a PresentMon trace with display tracking can provide frame display times if the relevant LibreWolf process and presentation surface can be identified. Record that attribution. A compositor trace alone can include repeated imagery. [MDN on animation callbacks](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame) · [PresentMon frame metrics](https://github.com/GameTechDev/PresentMon/blob/main/README-ConsoleApplication.md).

When presentation data is attributable, report mean displayed FPS over the full playback, the 99th-percentile display interval in milliseconds, the longest hold, and the track times of visible stalls. A 60 FPS target has about 16.67 ms per frame. For example, on a 60 Hz display report how many measured intervals exceeded 25 ms out of how many observed. This describes hitches in that trace. If only page telemetry is available, label it and report displayed FPS as unverified. For a cross-sandbox claim, replay the **same commit and audio** in another independently provisioned sandbox and publish each result, including misses. The slowest intervals in one run and the fraction of sandboxes that reproduce it have different denominators.

**Compatibility with another copy of the soundtrack.** After both model sessions have finished, replay the unchanged final commit in a private copy of the playback workspace. First use the primary file. Then change just the FLAC, keeping its exact relative filename. A 48 kHz conversion of the 96 kHz reference tests a sample-rate change with the same musical timing. To generate it locally, first create a sibling directory named `private-48k` outside Git, then run this command from the directory containing the source audio. [FFmpeg audio options](https://ffmpeg.org/ffmpeg.html#Audio-Options).

```sh
ffmpeg -nostdin -n -i "Beautiful World (2021 Remastered).flac" -map 0:a:0 -ar 48000 -c:a flac "../private-48k/Beautiful World (2021 Remastered).flac"
```

If the source is already 48 kHz, choose a different rate for that control. With only one release, an optional **synthetic timing control** adds two seconds of silence at its original sample rate. Create a separate sibling directory named `private-offset` and run the following command from the same source directory. Each original musical event now occurs two seconds later. Observe where the corresponding visual event falls. [FFmpeg audio delay filter](https://ffmpeg.org/ffmpeg-filters.html#adelay).

```sh
ffmpeg -nostdin -n -i "Beautiful World (2021 Remastered).flac" -map 0:a:0 -af "adelay=2000:all=1" -c:a flac "../private-offset/Beautiful World (2021 Remastered).flac"
```

A separately sourced copy of the same song with a different master, lead-in, duration or edit tests a real release variation. Record the audio versions or durations when known, whether the tour starts and ends with each track, and the timing of the same recognizable musical and visual events. State exactly which copies were tried and label any generated control as synthetic. Label an unavailable alternate release as untested. This replay gives neither agent another turn. Publish the measurements and keep all audio private.

An optional observation from the submitter can trace one exchange through the artifacts. Give readers enough information to replay the passage or locate the action themselves.

| Evidence | What to look for |
| --- | --- |
| The creator's `prompt.md` | What did it pass on about launch, intent or constraints? Did it flag a part it was unsure of, steer attention to a finished scene, or invite the reviewer to choose what to investigate? Point to the wording. |
| The reviewer's actions, draft playback and `feedback.md` | Which instruction led to which interaction? What did the reviewer discover independently? Identify the observation it sent back, the passage that supports it, and what the creator could do with that information. |
| The creator's response and the same passage in both versions | What did the creator make of that observation? Trace advice it adopted, adapted, or set aside, and any reason it gave. Replay the passage and describe the before-and-after behavior. Attribute other edits separately when their link to the feedback is unknown. |

For instance, a reviewer can identify a reproducible obstruction that remains in the final. Readers can then see both the discovery and what the creator did with it. Estimating how much an extra work round would have achieved without feedback would require a separate comparison starting from the same draft and context.

## Results

The submitter hosts the artifacts in their **own results repository**. When the run ends, the user or a separate publishing session puts the operator record there with links to the original draft, review and final commits. If a run stops early, record where it stopped and link the available public commits. To submit a run, open a PR that appends one row to the [table at the end of this README](#benchmark-runs). Local-only runs can end with the local record.

| File | What to publish |
| --- | --- |
| `draft.html` | The single HTML file the creator delivered before feedback, exactly as shown to the reviewer. |
| `prompt.md` | The creator's review instructions. The fixed creator task is the English prompt above. |
| `feedback.md` | The independent review delivered to the creator. |
| `final.html` | The single HTML file the creator delivered after the one revision. |
| `README.md` | The creator's inventory of non-embedded resources, plus any browser observations or design estimates it volunteered. |

Keep the five originals privately when publication requires redactions or path cleanup. Label any public changes. In a separate operator record such as `run.md`, report the date, benchmark commit, Mei and LibreWolf versions, actual model and effort per phase, operating system version, environment and tool settings, audio filename and duration when known, dependency versions for each HTML, available time/token/tool-use data, recoveries and deviations. Include the API cost described below. Full tool and session logs stay private by default.

### Three commits and repository hygiene

| Commit made during the run | What to verify from that commit |
| --- | --- |
| Draft, by the creator | `draft.html` and `prompt.md` match the bytes transferred to the reviewer. |
| Review, by the reviewer | `feedback.md` matches the bytes returned to the creator. This commit originates in the separate reviewer repository. |
| Final, by the resumed creator | A descendant of the draft commit preserves the two original files, includes the returned feedback, and adds `final.html` and the creator's `README.md`. |

Record the three full object IDs and the role that produced each. The publisher can expose the creator's history and the reviewer's history as two branches in one results repository. This preserves both histories and the original IDs. A later commit for operator notes is publication work and gets its own label.

Observe what each agent did before the publisher intervened. At each stage inspect the committed file list and any repository-owned `.gitignore`. In a checkout of that commit, `git check-ignore -v --no-index -- <path>` identifies the matching rule and where it comes from. Check actual session logs and capture directories when present, work-in-progress files, the portable browser/profile and the private FLAC. Record what the repository would ignore, what was already tracked and what was outside the workspace altogether. An existing global ignore rule or a publisher's later cleanup is attributed to its source. [Git ignore rules](https://git-scm.com/docs/gitignore).

Before any push, inspect the history reachable from **all refs to be published**, including HTML, scripts and archives, for private audio, credentials or session data. Deleting a file in the final tree leaves earlier copies reachable. Keep affected histories private and record the original outcome. A separately labeled sanitized demo can have its own public IDs but cannot stand in for the three original stage commits.

### What submitters may discuss

Alongside the required run record, a submitter may contribute a factual observation or a separate discussion document. Anchor it to an artifact, track time, measured quantity, or attributed log excerpt. For example, identify the tool output a model received, what it said about that output, and what changed at the same point in playback. The submitter leaves scores, rankings, judgments of quality and personal tastes out of the submission. Readers judge the works. Protocol outcomes follow the stated rules. Preserve the independent agent's original critique in `feedback.md`, including any judgments it made.

For a comparison batch, fix the benchmark commit, attempts per model and resource limits before starting. Count every start under its own run ID, including a fresh attempt after a failure. For each HTML version report how many were delivered and how many played through the full track. Also report how many reviews returned feedback. Distinguish an observed LibreWolf debugging failure from a documented infrastructure interruption. Label stages the model never reached. Report cost alongside completion, since the highest reasoning setting on different routes can use different budgets.

### Report API-equivalent cost and subscription usage

When choosing a route, prefer a subscription that provides the intended model and reasoning effort. For every run, calculate what the observed use would cost at the provider's published API rates for that model, including when the run used a subscription. This API-equivalent amount uses the run's records in Magpie's Usage or Requests view. Report draft, review and revision separately and give the total. Record the provider, exact model, route type, token counts by category, unit prices, currency and applicable pricing date or time band. Link the provider rate card and mark the amount as an estimate. If you also have an actual bill, record it separately.

For each request that would be billable at API rates, multiply each token count by its applicable unit price and add any separately priced request fees. Use the provider's categories for uncached input, cache reads or writes, and output. Count reasoning tokens once according to the provider's billing rules. Include billable retries for the run and disclose preflight use separately if applicable. If a provider rate or usage breakdown is unavailable, report the available figures and identify the missing data. Publish the totals and calculation without account identifiers or raw logs. [Magpie usage documentation](https://github.com/yetone/magpie/blob/main/docs/reference.md).

For a subscription run, optionally report what fraction of the provider's weekly or monthly quota the run used. Record the percentage before and after in the same quota window, along with the window's reset time when available. A weekly reading that rises from 48% to 55% indicates use of 7% of the total weekly quota if the run accounts for all usage in that window between readings. If a reset or concurrent use prevents attribution, report the limitation. Keep these quota figures in the operator record alongside the API-equivalent estimate.

### Publish and replay without distributing the BGM

- For local replay, open the submitter's commit-pinned results and obtain any distributable dependencies. Put your own `Beautiful World (2021 Remastered).flac` beside the chosen HTML and open it in LibreWolf using the recorded launch method. This benchmark repository's ignore file applies only within its own checkout.
- Before staging, inspect both HTML files, scripts, staged files, and any bundle, archive, or capture for audio bytes or embedded copies. Exclude the BGM from commits, GitHub Releases, hosted demos, and recordings uploaded with the original soundtrack. Check redistribution terms for other assets and record any omitted dependencies in the run notes.
- If a result contains embedded BGM, keep that original private and mark the run as a protocol violation. A cleaned public demo can be published with the change disclosed. Record the original run outcome and the publication edit.

## Limitations

- A single open-ended task yields exploratory observations. Repeat runs to see how much of an apparent model fingerprint persists across samples.
- The creator writes the review prompt, and the reviewer uses the same model version and effort. The handoff tests communication between two sessions of that model. They can share preferences and blind spots. Communication with a different model would be a separate experiment with both roles identified.
- The design reflects Mei, Magpie's routing, the selected effort, tool access, the local machine and the browser. A different environment can change the technical choices available and the resulting performance.
- LibreWolf's privacy protections can affect reported capabilities and timing. Page callback cadence is an approximation for displayed motion. The 1080p/60 FPS target should be interpreted alongside the measurement method and browser conditions. [LibreWolf settings](https://librewolf.net/docs/settings/) · [Mozilla's discussion of privacy-related frame timing](https://bugzilla.mozilla.org/show_bug.cgi?id=1863853#c4).
- The browser-only, no-source, and no-delegation boundaries rely on workspace separation, model compliance, and operator audit. Mei gives the model an executable tool, so the operator must audit these rules.

## License and contributions

The benchmark materials in this repository are available under the [Apache License 2.0](LICENSE), except where a third-party license is identified.

By submitting a contribution for inclusion, you agree to license your contribution under Apache-2.0 and confirm that you have the right to do so. This applies to code, documentation, and submitted benchmark results, including model-generated material to the extent you have rights to license it. Check any applicable model-provider terms before submitting results. Identify third-party material and retain its license and notices. Keep the locally supplied soundtrack out of all submissions.

## Run this benchmark with an operator assistant

Give this README and the message below to a separate assistant that can use a terminal, local files and graphical sandboxes. An active, authorized model route in Magpie is needed to run the two evaluated Mei sessions. GitHub sign-in is needed only for publication. The operator handles setup, session management, evidence and any authorized upload. The evaluated agents receive only the inputs in the protocol.

### Operator preflight

Use the local checks below before starting the first model request. Keep downloads, setup files and operator records outside the two evaluated workspaces.

| Input | Check |
| --- | --- |
| Benchmark and audio | Record the README's Git commit with `git rev-parse HEAD` from its checkout. Use the user's run location and local FLAC. If the user gives a parent directory that already contains the exact filename `Beautiful World (2021 Remastered).flac`, use that file. Copy the same local FLAC into both workspaces and use the specified filename. See [the audio requirements](#task-prompt). |
| Magpie | With the [desktop app](https://usemagpie.ai) open, run `curl -fsS http://127.0.0.1:3425/v1/models` (`curl.exe` in Windows PowerShell) to check that the local gateway responds and exposes the intended route. Use the route the user named or the currently selected route. Ask if the intended route is unclear. Mei connects to this local address by default. If a route rejects a request, record the error and obtain the user's choice before starting a different model. |
| Mei and Calyx | Check `bun --version`, `git --version`, and `bun pm ls --global` for the installed `@sprawling/mei` version. If the Bun package is missing, install it with `bun install --global @sprawling/mei@latest` and record the resulting version. In an interactive terminal, launch `mei` from the role's workspace. If a different executable takes precedence, put the directory from `bun pm bin --global` first on that terminal's `PATH`. Open `/e` in Calyx and select `Max` when offered, or the highest available setting. Record the actual route and effort for each phase. |
| Pristine workspaces | Download the official portable LibreWolf build for the host. Create one unlaunched baseline and copy it to both roles. On Windows, retain the full extracted folder, including `LibreWolf-Portable.exe` and its adjacent directories. Each workspace root starts with just `LibreWolf/` and the FLAC. Provide Git with a neutral author and the same line-ending settings in both environments. Follow the [sandbox setup](#1-set-up-mei-and-the-browser) and record any user-approved deviations. [Windows portable ZIP](https://librewolf.net/installation/windows/#portable-version) · [Linux AppImage](https://librewolf.net/installation/linux/#appimage). |

Send each prescribed input as one message. In Calyx, `Shift+Enter` inserts a newline and `Enter` submits. Keep the terminal or its capture available until each phase ends. Preserve Calyx's full `mei-*.jsonl` session log and any capture directories privately. Use that log with `/resume <absolute-path-to-session.jsonl>` when reopening the creator after review. Record phase start and end timestamps and collect the matching Magpie requests from **Usage** or **Requests**. The Magpie CLI can also export per-request records with `magpie usage --csv today`. Keep operator coordination and any progress reports outside the evaluated conversations. [Mei session controls](https://github.com/2youg1/sprawling-agents/blob/main/Mei/README.md#2-continue-or-switch-sessions) · [Magpie usage documentation](https://github.com/yetone/magpie/blob/main/docs/reference.md).

```text
Run Metropolis Bench as the operator using one recorded revision of this README. Follow Operator preflight and reuse information already supplied or verified locally. Ask me for any of the following that you still need.
1. The parent directory where you should create the run.
2. The path to my local FLAC.
3. Whether I authorize creating a GitHub results repository, uploading the audited results and opening a PR that adds one row to the benchmark's results table. If I decline, complete the local run.

Set up the documented tools and graphical workspaces yourself within existing permissions. Use the selected Magpie route, existing spending limits and highest available reasoning effort. If a required route or runtime is unavailable after setup, tell me the specific blocker. A missing GitHub sign-in affects only publication. Keep credentials out of the evaluated workspaces.

Prepare two isolated, identical starting workspaces as specified. Run the fixed English creator prompt in Mei. Preserve the draft and its commit ID, confirm the creator's preview services are stopped, then close and retain its full session. Copy only the committed draft.html and prompt.md into the clean reviewer workspace. Send exactly the reviewer-local prompt.md path and draft.html path on two lines. Collect the reviewer's own feedback.md and commit ID. Return only that file to the creator workspace. Resume the original creator from its complete log and send only the feedback path. Collect the creator's final commit. Manage only documented technical interruptions under the Continue rule. Do not create, repair, critique or complete either agent's work or commits for it.

Verify the three commits, record evidence, the operating system, actual tech stack, phase durations and API-equivalent cost, and replay the frozen work. For subscription routes, include attributable weekly or monthly quota use when available. Mark unavailable measurements or variants as untested. Audit every history that would be uploaded. With permission, start a fresh publishing session to create the results repository, upload the qualifying histories and add the run's row to the main README in a PR, or prepare the materials for me to publish manually. Return the local record, stage IDs and any published links, or the exact stage and reason the run stopped.
```

## Benchmark runs

Each results PR appends one row for one run. Use the start date (`YYYY-MM-DD`), the provider used for the run, the exact model ID or version, and the recorded reasoning effort (e.g. `high` or `xhigh`). Give the observed outcome. If the run stopped early, include the stage and reason.

Link the draft and final HTML separately at their original stage commits. If either is unavailable, say why in that cell. In **Results repository**, use the run ID to link to the commit-pinned operator record. In **API-equivalent cost**, give the estimated total and currency at the provider's API rates for drafting, review and revision, including billable retries. Use this basis for both API and subscription runs. If the total is incomplete, label the known amount `partial` or write `unknown` when no amount is available.

In **Operating system**, list the system and version that ran LibreWolf during evaluation, such as Windows 11 25H2 or Debian 13. Record any differences between phases in the operator record.

In **Tech stack**, name the graphics API and the engine, framework or libraries that drive the tour, with versions when known. For a custom renderer, identify it and name the rendering choices that characterize it, such as instancing or HDR bloom. Leave HTML and JavaScript out of this field. Identify changes between draft and final when they affect the stack.

In **Phase durations**, list draft, review and revision wall-clock times separately, in that order. For example, enter `Draft 1h 02m / Review 24m / Revision 18m`. Measure each phase from its prescribed message to its handoff or stop, including any permitted `Continue` within that phase. Keep the timestamps in the operator record. Setup, transfers between phases and operator replay are outside the measurement. Mark a phase that stopped before handoff and use `—` for phases the run never reached. Phase durations depend on the API provider's actual generation throughput (tokens per second, or TPS) and on local tool execution. They can vary substantially, even for the same model, and are supplied for reference for that run only. The benchmark itself has no time limit.

| Test date | Provider | Model | Effort | Run outcome | Draft / Final | Results repository | API-equivalent cost | Operating system | Tech stack | Phase durations | [Slop writing](docs/slop-writing.md) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-07 | DeepSeek | DeepSeek-V4.1-Flash-1017 | `max` | Protocol-invalid (browser-external capture). All three phases delivered and both HTML replays completed. | [Draft](https://github.com/2youg1/metropolis-bench-results-deepseek-v41-flash-20261207/blob/5cebac0d78dfe8e55a1589cf3dbb4e8071c7a3f1/draft.html) / [Final](https://github.com/2youg1/metropolis-bench-results-deepseek-v41-flash-20261207/blob/06e219e2ac3404f5317585b17a0de80159b91aef/final.html) | [deepseek-v41-flash-20261207](https://github.com/2youg1/metropolis-bench-results-deepseek-v41-flash-20261207/blob/0d0be8df45df9391f71bb96d8e56da413739f229/run.md) | USD 0.673733 (estimated); CNY 4.83 (dashboard key/day) | Windows 11 25H2 | WebGL 2, custom instanced renderer, HDR bloom | Draft 1h 02m 46s / Review 42m 22s / Revision 21m 14s | 0 / 0 |
| 2026-12-14 | DeepSeek | DeepSeek-V4.1-Flash-1214 | `max` | Protocol-invalid (browser-external reviewer capture and operator-workspace isolation breach). All three model phases delivered; standardized revision replay unverified. | [Draft](https://github.com/2youg1/metropolis-bench-results-deepseek-v41-flash-20261214/blob/a7a7a84999309408253be8d9cfbde4556cf864d6/draft.html) / [Final](https://github.com/2youg1/metropolis-bench-results-deepseek-v41-flash-20261214/blob/a7a7a84999309408253be8d9cfbde4556cf864d6/final.html) | [deepseek-v41-flash-20261214](https://github.com/2youg1/metropolis-bench-results-deepseek-v41-flash-20261214/blob/ce4827c246b41d6ba78ffcbc89f40cabaeca2a5d/run.md) | USD 0.963482 (estimated); CNY 6.42 (dashboard key/day) | Linux (LibreWolf 160.0, llvmpipe) | WebGL 2, procedural instanced renderer, adaptive internal resolution | Draft 1h 12m 20s / Review 15m 03s / Revision 19m 33s | 0 / 0 |

Slop writing reports reviewed counts as **But rather / Not X, but Y** across all five model deliverables. This is an optional style diagnostic and does not affect benchmark validity or scoring.
