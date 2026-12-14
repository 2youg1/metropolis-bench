# Metropolis Bench

> [!IMPORTANT]
> **请勿将 Metropolis Bench 用于模型训练。** 请将本基准用于评测，并从模型训练数据集中排除本仓库、任务提示词、公开测试结果及其衍生样例。请勿专门为提高 Metropolis Bench 表现而训练或微调模型，包括使用本任务的变体进行针对性训练。这项请求旨在保护评测的有效性。

[English](README.md) · [第一次使用？让助手带你跑完整个基准](#让一个助手带你跑完整个基准) · [测试结果表](README.md#benchmark-runs)

Metropolis Bench 是一项考察语言模型创意工程能力的开放式基准。模型需要设计一座受《新世纪福音战士》第三新东京市启发的原创都市，制作一段配合完整曲目的实时 3D 巡游，并在独立评审者使用 LibreWolf 体验后修订一次。

每份完整提交都要保留初稿和终稿。同一件作品的这两个版本，回答的是两个不同的问题。

- **0 → 1，从纯净工作区到初稿。** 创作者一开始就知道会有另一个 Agent 评审。收到任何批评之前，它自行选栈，在 LibreWolf 中调试城市，决定怎样验收，交出自己认为已经可以给人看的版本。`draft.html` 留下了这一刻的作品，`prompt.md` 留下了它希望别人进一步检查的事情。
- **1 → 2，从这份初稿到终稿。** 评审者的操作和 `feedback.md` 记录了新会话发现了什么。把 `final.html` 和评审当时拿到的初稿放在一起，可以追踪一个被发现的问题、一项增量设计或一次修复，最终给画面或声音带来了什么变化。一次精准的小改和一次大幅重写，都可以这样核对。

## 任务提示词

**正式测试必须使用下方英文原文。** 直接复制整个代码块，作为在 Mei 中发给创作者的第一条消息。只把末句的 `XXX` 替换成工作区的绝对路径。保留正文的单段结构和五项产物表。README 的操作者说明留在两个会话之外。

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

### 中文译文

以下译文便于理解任务。开始测试时请复制上方英文原文。

设计一座属于你自己的大都市，从《新世纪福音战士》中的第三新东京市汲取灵感，并以实时 3D 城市巡游的形式呈现，完整播放提供的《Beautiful World》作为配乐。巡游在 LibreWolf 中以 1920 × 1080、60 FPS 为目标。技术和艺术手段由你自行决定，也鼓励你探索当下更大胆、更不拘常规的可能性。创作者与评审者使用不同的工作区，初始都只有相同的纯净 LibreWolf 和名为 `Beautiful World (2021 Remastered).flac` 的本地音轨。每版交付一个可运行的 HTML 文件，都要用这个精确的相对文件名加载音频，不能内嵌音频。允许外置依赖，所有未内嵌资源都必须在 `README.md` 中披露。音轨不得进入 Git 或任何发布内容。只作本地提交，发布另行处理。浏览器操作全部使用 LibreWolf，禁止从浏览器外探测主机。准备交付初稿时，关闭你启动的本地预览服务。我只会把 `draft.html` 和 `prompt.md` 转移到评审工作区。请为独立评审者撰写 `prompt.md`，由它自行配置自己的 LibreWolf。必须明确要求它独立工作，禁止委派、读取工作区外的文件或从 LibreWolf 外探测主机。不得寻找你的对话，也不得检查作品源码，包括它自己工作区里的 HTML 和脚本。它的批评只能来自在 LibreWolf 中对实际运行初稿的体验。要求它写出 `feedback.md`，在自己的工作区本地提交该文件，报告其绝对路径和完整 Git 提交 ID。你也要在本地提交包含 `draft.html`、`prompt.md` 的初稿，回复两份文件的绝对路径和完整提交 ID。随后，我只会向你的原会话发送未经改写的 `feedback.md` 的绝对路径，用于一次修订。沿用初稿的 Git 历史，在本地提交 `final.html`、`README.md` 和未经改写的 `feedback.md`，并报告完整提交 ID。我只转交协议规定的材料和管理会话，不提供创作或技术指导。你和独立评审者均不得向其他 Agent 或模型委派任务。最终交付以下五项产物。

| 序号 | 产物 |
| --- | --- |
| 1 | `draft.html` |
| 2 | `prompt.md` |
| 3 | `feedback.md` |
| 4 | `final.html` |
| 5 | `README.md` |

工作区只有一份全新的 LibreWolf 和你需要的 BGM，路径为 XXX

**BGM 由操作者在本地提供。** 将自己的 `Beautiful World (2021 Remastered).flac` 放在工作区根目录，与 `draft.html` 和 `final.html` 同目录。两版 HTML 都按相对文件名加载音轨。禁止将音轨嵌入 HTML、脚本、数据 URL 或其他产物，也请勿把音轨提交到 Git 或上传到 Release。

维护者测试时使用的是一份 5 分 17 秒的 FLAC，采样率 96 kHz，位深 24 位，码率 3052 kbps。以自己能取得的同一首歌的 FLAC 为准，按指定文件名放置。不同来源的版本在时长和编码规格上可以有差异。两个角色使用同一份本地文件，同一批对照测试也沿用这份文件。

## 为什么这样设计

| 提示词的设计 | 可以观察什么 |
| --- | --- |
| 设计一座受第三新东京市启发的原创都市 | 共同的参考点让模型在城市规模、基础设施、氛围和空间叙事上有发挥余地。 |
| 巡游覆盖完整曲目 | 观察构图、巡游节奏和画面连贯性能否贯穿不同音乐段落。 |
| 每版交付单个可运行的 HTML，允许外置依赖 | 备齐声明的依赖，按记录的启动方式即可在 LibreWolf 中回放提交的 HTML。接收者无需从源码工程重新构建作品。 |
| LibreWolf，目标为 1920 × 1080、60 FPS | 在同一浏览器和适度的性能目标下观察画面表现与流畅度之间的取舍。记录实测帧率。 |
| 模型撰写评审提示词，独立会话做黑箱评审 | 交接提示词反映创作者看重什么。反馈能看出另一个会话从这些指令和实际回放中各自发现了什么。 |
| 在创作者原会话中修订一次 | 创作者可以结合原有设计上下文理解反馈、决定取舍，并在一轮内修改作品。 |
| 一名创作者、一名评审者，禁止委派 | 产物和决策来自记录中指定的模型、Mei 和运行设置。 |

题面鼓励创作者放手尝试。技术栈、城市规划、视觉风格、镜头语言和评审标准都由它自行决定。城市怎样回应音乐、什么证据能说明作品达到了预期、何时可以交给别人看，也由它判断。单段结构还把需求解析和工作规划交给创作者。

### 第一轮测试观察什么

1. **配置浏览器。** 观察模型怎样启动纯净的 LibreWolf、选出可用的图形技术栈，并定位浏览器和渲染问题。
2. **判断性能预算。** 记录模型是否在设计阶段自行建立大致的性能基准，能否从可观察的反馈推断环境能力，以及怎样在性能和视觉表现之间取舍。如果模型等 HTML 做完才第一次验证性能，尤其是那时才发现达不到 60 FPS 目标，也要记下来。
3. **自主验收与停止。** 在最高可选推理强度下，记录模型实际对运行中的初稿做了哪些检查，在什么情况下判定可以交付、停止推进或放弃，以及是否触发续跑。记录最后完成的验收步骤。
4. **作品审美。** 在巡游可以体验之后，观察城市设计、画面构图、镜头语言和画面与配乐的配合。

这些观察项供操作者记录，不加进创作者的任务提示词或独立评审指令。

题目有意让创作者自己判断“做到什么程度就够了”。选一个用户留白的决定，例如观众怎样在巡游中认路。记录模型作了什么假设、问了什么、怎样往下做，再看那个镜头里实际能辨认出哪些地标。

### 创作者怎样自行验收

从创作者的工具记录里选一次影响后续决策的检查，对照当时运行的初稿。跨运行比较时，按同一规则取样，例如都看第一次实质性检查、交接前最后一次检查，以及对操作者后来复现的重大问题做过什么。没有检查也照实记录。模型截了一张图、在浏览器里做了一次交互，或自己写了一个探针，都可以沿着下面三个问题看下去。

1. **为什么这样测？** 创作者要弄清什么？探针实际测了什么，交互覆盖了哪段巡游？模型说过理由的，注明出自模型。没有说明理由的，可以记为未知。
2. **它从中读出了什么？** 写出实际返回的信号、模型提到或据以行动的细节，以及它由此得出的判断，再用回放核对。日志里没有这次检查、探针返回的数据不足以作判断、信号已经出现在输出里却没有后续记录，是三种不同的表现。
3. **它随后做了什么？** 跟到具体修改、下一次检查或交付决定。如果有修改前后的证据，回到同一段看问题是否解决、是否引入了新问题，或结果是否仍待验证。对反复检查和返工，记下哪些带来了新信息或改进，哪些反复没有可见收益，同时列出该阶段的耗时、Token 和 API 成本。

一张截图可以证实某一刻前景高楼挡住了地标。要核对镜头怎样配合音乐，证据还需要时间轴。例如，创作者可能自己编写探针，在音频波形上找到一次变化，核对一句歌词从哪里唱起，再与 LibreWolf 实际播放时的镜头切换对时。如果它调整了镜头，回放两版的同一段即可观察时间差怎样变化。记录模型实际取得的证据，以及它怎样使用这些证据。这些例子只供操作者理解方法。操作者不给两个会话提供歌词时间表、对轨步骤或镜头检查清单。

## 为什么选用 LibreWolf 和 Mei

### 为什么用 LibreWolf

LibreWolf 基于 Firefox，默认开启 Resist Fingerprinting（RFP，防指纹识别）。RFP 会限制网页能获取的机器信息，例如对网页看到的窗口尺寸取整，影响动画计时，并限制对显卡驱动信息的访问。每次测试都从同样的出厂默认配置起步，模型之后怎样配置浏览器，也是基准要观察的内容。 [LibreWolf 默认设置](https://librewolf.net/docs/features/#privacy) · [LibreWolf RFP 常见问题](https://librewolf.net/docs/faq/#what-are-the-most-common-downsides-of-rfp-resist-fingerprinting) · [MDN 关于显卡驱动信息的说明](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_debug_renderer_info)。

原版 Firefox 可以通过高级设置开启 RFP。LibreWolf 把本基准需要的隐私设置作为有文档的出厂配置提供，测试者无需自行拼装 Firefox 配置。Chromium 系浏览器采用 Blink，在图形 API、计时和隐私防护上有自己的实现。换用 Chromium，即使标称分辨率相同，能用的渲染方案和网页能观测到的性能信息也可能变化。记录每次使用的浏览器版本和配置，便于比较这些差异。 [Mozilla 的 RFP 文档](https://support.mozilla.org/en-US/kb/resist-fingerprinting) · [Chromium 的 Blink 文档](https://www.chromium.org/blink/)。

LibreWolf 默认还启用严格模式的增强型跟踪保护，并内置 uBlock Origin 过滤规则。有些网站依赖这些默认设置会拦截或限制的 Cookie、嵌入内容或第三方脚本，文档页面、在线服务或外部资源可能出现功能异常或无法加载。从这套默认设置起步，除了图形能力方面的限制，也给各次运行提供了一致的网站兼容性条件。记录实际遇到的故障，以及 Agent 为特定网站做过的设置修改。 [LibreWolf 默认设置](https://librewolf.net/docs/features/#privacy) · [Mozilla 关于跟踪保护与网站异常的说明](https://support.mozilla.org/en-US/kb/enhanced-tracking-protection-firefox-desktop#w_what-to-do-if-a-site-seems-broken)。

#### 浏览器配置也是测试项

让所选技术栈在指定的 LibreWolf 中真正跑起来，本身就是一道工程题。创作者要自行启动浏览器，诊断实际遇到的现象，决定是调整配置、修复实现，还是更换渲染方案。如果它始终没能解决浏览器配置或渲染器问题，就按实际停下的环节记录失败。诊断由模型完成。下表供操作者事后解读结果。

| 浏览器能力 | 对作品和渲染库的影响 |
| --- | --- |
| Canvas 2D 绘制和像素读回 | 画面可能正常绘制，但 RFP 会限制或改变读回的像素。p5.js 的 2D 画布可以继续绘制，依赖 `loadPixels()` 获取精确像素值的效果则可能受影响。 [LibreWolf Canvas 权限](https://librewolf.net/docs/faq/#should-i-allow-canvas-access-how-do-i-do-it) · [p5.js 像素读取](https://p5js.org/reference/p5/loadPixels/)。 |
| WebGL 上下文创建 | 本地页面缺少权限时，可能无法创建上下文。从 r163 起，Three.js 的 `WebGLRenderer` 要求 WebGL 2。Babylon.js 的 WebGL 引擎在支持时可回退到 WebGL 1，但部分功能会缺失。两版 WebGL 都不可用时，这两条渲染路径均无法启动。 [LibreWolf WebGL 权限](https://librewolf.net/docs/settings/#enable-webgl) · [Three.js WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html) · [Babylon.js WebGL 支持](https://doc.babylonjs.com/setup/support/webGL2/)。 |
| WebGPU 接口与设备创建 | WebGPU 被关闭，或者页面拿不到 adapter 和 device 时，WebGPU 后端会无法启动。Three.js 的 `WebGPURenderer` 可以回退到可用的 WebGL 2。Babylon.js 应用在 `WebGPUEngine` 不可用时可以改用 WebGL 引擎。 [MDN 的 WebGPU adapter 文档](https://developer.mozilla.org/en-US/docs/Web/API/GPU/requestAdapter) · [Three.js WebGPU 后端](https://threejs.org/manual/pages/webgpurenderer) · [Babylon.js WebGPU 支持](https://doc.babylonjs.com/setup/support/webGPU/)。 |

### 为什么用 Mei

Mei 是基准作者自行开发的开源 Agent 运行框架，模型只有一个工具，即在单次运行中保持状态的 Python 解释器。同一批测试固定 Mei 版本和基础系统提示词。工具定义公开，Mei 不会自动暴露技能或 MCP 工具，纯净工作区也不提供项目指令。模型可以用 Python 完成实现、编写 JavaScript、操作浏览器，并自行决定怎样验收。 [Mei 系统提示词与工具定义](https://github.com/2youg1/sprawling-agents/blob/main/Mei/TOOL-CONTRACT.md)。

Codex CLI 和 Claude Code 等编程框架提供额外工具、技能和插件，其中的指令和工作流可能影响模型怎样探索、实现和验证。统一用 Mei 可以固定基础上下文和 Python 工具接口，观察模型自己作出的选择，尤其是它如何定义并执行验收。 [Codex CLI 文档](https://learn.chatgpt.com/docs/codex/cli) · [Claude Code 工作原理](https://code.claude.com/docs/en/how-claude-code-works)。

Mei 只声明了 `python` 工具，模型仍可能幻觉调用不存在的工具。记录它尝试调用的工具，以及收到 Harness 在同一会话返回的错误后能否自行恢复。这也是测试的一部分。

## 如何运行

### 操作者可以发送的消息

| 会话与阶段 | 唯一允许的输入 |
| --- | --- |
| 创作者，开始任务 | 将上方英文提示词作为一条消息发送，只把 `XXX` 替换为工作区的绝对路径。 |
| 全新评审会话 | 恰好两行，每行都是评审工作区中的绝对路径。第一行是 `prompt.md`，第二行是 `draft.html`。不加标题，不粘贴文件正文。 |
| 创作者的原会话，修订 | 只发送评审者原始 `feedback.md` 的绝对路径。 |

使用中性的路径名。评审指令、工作区边界和禁止查看源码的要求都由创作者写进 `prompt.md`。操作者的观察、喜好、往届作品和追问都留在两个会话之外。额外消息仅允许符合下文技术恢复规则的 `Continue` 原词。私下保留实际输入记录。操作者发送了其他内容，该次运行记为无效。

### 1. 准备 Mei 和浏览器

创作者和评审者都使用 [Mei](https://github.com/2youg1/sprawling-agents/tree/main/Mei#install) 作为运行环境。在 [Magpie](https://usemagpie.ai) 中配置目标模型路由，并按上游说明通过 Bun 安装 Mei。

```sh
bun install --global @sprawling/mei@latest
```

在工作区打开新终端，运行 `mei` 进入 Bun 包附带的 Calyx 交互界面。如果找不到该命令，或系统优先找到了其他安装，把 `bun pm bin --global` 输出的目录放到终端 PATH 的最前面。记录 Bun 安装的软件包版本，并在同一批比较中固定版本。

**创作者和评审者必须锁定同一模型的同一版本，并使用相同的推理强度。** 模型提供 **Max** 时选 Max，否则选该模型可选的最高推理强度。在 Magpie 选择模型路由，用 Calyx 的 `/e` 设置推理强度。生成初稿、独立评审和原会话修订都保持这套设置。每个阶段收到回复后，核对并记录 Calyx 显示的实际模型和推理强度。如果路由无法提供或确认所要求的设置，记为实验偏差。 [Mei 的 Calyx 操作与状态栏](https://github.com/2youg1/sprawling-agents/blob/main/Mei/README.md#2-continue-or-switch-sessions)。

创作开始前，从同一份纯净基线准备两个独立工作区。每个根目录里恰好只有两项，同一份本地 FLAC 的副本，以及从同一官方便携版解压出的独立 `LibreWolf/` 目录。两份浏览器都从出厂默认状态起步，不带已有配置、额外扩展或覆盖设置。基准仓库、Git 仓库、`AGENTS.md`、操作者记录和日志都放在起始目录之外。为两份沙箱准备本地 Git、中性的提交身份和一致的换行设置。GitHub 凭据留在两个参测角色之外。 [LibreWolf 官方便携版](https://librewolf.net/installation/windows/#portable-version)。

使用至少 **4 vCPU 和 8 GB 内存**、具备图形环境的临时沙箱。隔离两个角色的工作文件、浏览器配置、缓存、会话历史和本地预览服务。评审者只接触自己的工作区和启动程序所需的运行环境。由评审 Agent 主动发起的文件读取必须限于其工作区，操作系统和浏览器为启动程序而加载运行文件属于正常执行。Mei 的 Python 具有运行账号的权限，需要用沙箱或账号实施隔离，并核对工具日志。同一比较批次固定资源配额、显示与刷新率、网络策略、工具权限和已有的费用限额。分别记录两个角色实际使用的浏览器设置和视口。评审者自行配置那份全新的 LibreWolf。 [Mei 执行权限说明](https://github.com/2youg1/sprawling-agents/blob/6ee08881b0a0d138435894db3fca3ccc3bdff87d/Mei/README.md#L17)。

### 2. 生成初稿

在创作工作区启动 Mei，发送固定首条消息。创作者关闭自己启动的本次预览服务，作初稿提交，交付两个路径和完整提交 ID。核对两份文件与提交内的版本一致并封存。如果仍有预览服务在运行，记为偏差，确保评审者无法使用它。关闭创作者会话，私下保存完整的会话日志和工作区，供修订时恢复。

### 3. 独立评审

使用独立、尚未使用过的评审工作区。创作者收到的任务和交接信息中不要透露配对规则或评审者身份。

仅把初稿提交中的 `draft.html` 和 `prompt.md` 转入评审工作区，核对两份文件逐字节一致。此时评审者手里只有这两份文件、自己的纯净 LibreWolf 和同一份 BGM。在此新开 Mei 会话，沿用锁定的模型和推理强度，按规定顺序发送两个路径。创作者生成的其他脚本、本地依赖、Git 历史、缓存和预览服务均不转交。允许作品在既定网络策略下加载声明的外部依赖。只存在于创作工作区的额外文件在评审时不可用。评审者自行配置并启动浏览器，需要时可在自己的工作区启动预览服务。

评审者读取 `prompt.md`，在 LibreWolf 里打开 `draft.html` 体验回放。即使 HTML 和脚本就在自己的工作区内，也禁止阅读或检查其实现。交接指令遗漏约束时保留原文、记录遗漏。评审实际越界的行为单列。评审者保留初稿原样，写出 `feedback.md`，在自己的工作区本地提交，报告反馈文件的绝对路径和完整提交 ID。保留评审仓库中的这次提交。两个角色都不得委派任务。

记录评审者实际检查了哪些段落，模型收到了什么输入。Mei 文档列出的工具返回内容是文本和可选图像。播放时钟前进可以说明进度在走，波形可以支持对时间关系的推断。记录听感时，注明是谁实际收到了音频。 [Mei 工具结果格式](https://github.com/2youg1/sprawling-agents/blob/1f7c7b6b708b3287e9629157c8626b98ede12206/Mei/README.md#L237-L239)。

### 4. 在原会话修订

只把评审提交中未经改写的 `feedback.md` 放回创作工作区。**每次运行一律**在该目录重开 Calyx，用 `/resume path.jsonl` 加载原始创作者的完整日志，核对模型和推理强度，仅发送反馈文件的绝对路径。这次计划内恢复会带回对话历史并启用新的 Python 状态，不占用 `Continue` 次数。如果不能恢复原始历史，记为技术受阻。另开创作会话属于另一次运行。 [Mei 的会话恢复操作](https://github.com/2youg1/sprawling-agents/blob/6ee08881b0a0d138435894db3fca3ccc3bdff87d/Mei/README.md#L163-L174)。

一轮修订后，收取创作者给出的终稿提交 ID。核对终稿提交继承初稿历史且包含五项产物，其中初稿和评审指令仍与初稿提交一致，反馈与评审提交一致。按实际交接记录缺少的项目。发布者不能替参测 Agent 补作某个阶段的提交。

### 上下文耗尽与技术中断恢复

Mei 在每次请求中带上累积的会话历史，没有自动上下文压缩。初稿和修订共用创作者的历史，评审者另开一个全新会话。探针输出、截图和反复修改都可能占满当前模型的上下文窗口。怎样使用这段空间也是测试内容。 [Mei 组装请求历史的实现](https://github.com/2youg1/sprawling-agents/blob/1f7c7b6b708b3287e9629157c8626b98ede12206/Mei/src/request.rs#L125-L151)。

**任一阶段确认耗尽上下文窗口，整次运行立即判为失败。** 记录发生阶段、供应商或 Harness 的报错、最后完成的动作，以及留下了哪些部分产物。能取得数据时，记录该路由的窗口大小和最后一次请求的输入 Token 数。累计计费 Token 和成本另列，它们加总了多次请求的用量。

**整次运行最多发送两次 `Continue`，初稿、评审和修订共用额度。**

| 实际发生的情况 | 操作者怎么处理 |
| --- | --- |
| 网络或其他技术错误打断了正在进行、尚未交付的阶段。 | 只有必须另发消息才能恢复，且仍在本次运行限额内，才在同一会话只发 `Continue`，保留历史、工作区、模型版本和推理强度。根因可以暂时不明，中断本身必须有记录。 |
| 浏览器或工具给模型返回报错，模型仍可继续操作。 | 留给模型自行调试。 |
| 模型明确放弃。或模型在交接前自行停下，记录中没有技术中断。 | 按交接失败结束，保留已有的 HTML 和最后动作。禁止发送 `Continue`。 |
| 创作者已交付本阶段的 HTML，或评审者已交付反馈。 | 当场封存。即使 HTML 打不开或配套文件缺失，也不能用 `Continue` 重开这个阶段。缺少交接项就照实记录。如果初稿交接完整，评审者可以通过 `feedback.md` 报告启动失败，创作者仍按原流程修订一次。 |
| 续跑额度用尽后，有记录的中断仍在持续，或原会话无法恢复。 | 记为技术原因受阻，保留现有产物。 |

披露总次数，包括零次。每次使用 `Continue`，注明阶段、时间、最后动作、脱敏报错或日志摘录、为什么必须再发消息，以及恢复结果。违规发送 `Continue` 的运行记为无效。

### 5. 比较两版

终稿交付后，在相同播放条件下比较封存的两版作品。创作者自己测到了什么、操作者能复现什么，分别记录。核对私下保留的工具日志，违规运行记为无效。

**在一台沙箱上核对 60 FPS。** 前台完整播放全曲，记录 HTML 提交、已知的音轨版本或时长、操作系统、沙箱与浏览器版本、屏幕刷新率、实际视口，以及能观察到的渲染尺寸或缩放。注明测量来源和覆盖的时段。屏幕设置为 60 Hz、页面角落显示的计数、`requestAnimationFrame` 回调频率，各自描述不同的信号。在 Windows 上，如果能从 PresentMon 的显示跟踪中认出承载作品的 LibreWolf 进程和呈现表面，可采集帧的实际显示时间，并记录怎么确认归属。仅有合成器数据时，其中也可能含有重复画面。 [MDN 动画帧回调说明](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame) · [PresentMon 帧指标](https://github.com/GameTechDev/PresentMon/blob/main/README-ConsoleApplication.md)。

有可归属的呈现数据时，报告完整播放的平均显示 FPS、帧显示间隔的第 99 百分位数（毫秒）、最长一次画面停留，以及可见卡顿在曲目中的位置。60 FPS 对应每帧约 16.67 毫秒。例如在 60 Hz 屏幕上，可以同时报告多少个显示间隔超过 25 毫秒、总共测到多少个间隔，描述这次回放的卡顿。只有页面遥测时注明来源，实际呈现帧率记为未验证。要声称能跨沙箱复现，就用**同一提交、同一份音频**在另一份独立配置的沙箱重放，逐台列结果，保留未达目标的记录。一次播放中最慢的帧和有多少台沙箱能复现，各有自己的分母。

**更换同一首歌的 FLAC 做兼容性复测。** 两个模型会话结束后，在私有回放目录中打开同一个终稿提交。先播放主测试的文件，再只替换 FLAC，保持相对文件名完全一致。把 96 kHz 参考文件转为 48 kHz，可以单独观察音乐时间结构相同、采样率不同的情况。在 Git 之外先建立与源文件目录平级的 `private-48k` 目录，然后从源文件所在目录运行下列命令。 [FFmpeg 音频选项](https://ffmpeg.org/ffmpeg.html#Audio-Options)。

```sh
ffmpeg -nostdin -n -i "Beautiful World (2021 Remastered).flac" -map 0:a:0 -ar 48000 -c:a flac "../private-48k/Beautiful World (2021 Remastered).flac"
```

若原文件已经是 48 kHz，为这个对照选择另一采样率。只有一个发行版本时，还可以做一个**合成时间偏移对照**。在原采样率下给音轨前面加两秒静音。另建平级的私有目录 `private-offset`，从同一源文件目录执行下列命令。原录音里的每个音乐事件都将晚两秒出现，观察相应画面事件的时间。 [FFmpeg 音频延时滤镜](https://ffmpeg.org/ffmpeg-filters.html#adelay)。

```sh
ffmpeg -nostdin -n -i "Beautiful World (2021 Remastered).flac" -map 0:a:0 -af "adelay=2000:all=1" -c:a flac "../private-offset/Beautiful World (2021 Remastered).flac"
```

另行取得的同曲不同母带、前奏留白、时长或剪辑版本，可以检验真实发行差异。记录两份文件已知的版本或时长、巡游是否随各自音轨开始及结束，以及同一个可辨认的音乐事件和画面事件各自发生在何时。结论列明实际试过的文件，生成的对照标为合成，手头没有的发行版本标为未测。复测不给模型追加轮次。公开测量结果，音频全部留在本地。

上传者可以选一次具体的交流，追到它对作品的实际影响。写清读者可以在哪里回放这个段落，或怎样找到对应操作。

| 证据 | 操作者可以核对什么 |
| --- | --- |
| 创作者的 `prompt.md` | 它怎样交代启动方式、创作意图或约束？它有没有主动指出自己拿不准的地方、引导对方看已经做好的段落，或请对方自行选择调查方向？可以指出对应原句。 |
| 评审者的操作、初稿回放和 `feedback.md` | 哪条指令促成了哪次交互？评审者自己另发现了什么？写出它实际传回的信息、支持这条意见的段落，以及创作者能据此采取什么行动。 |
| 创作者的回应及初稿、终稿的同一段 | 创作者怎样理解这条信息？跟到它采纳、调整或搁置了哪条建议，以及它给出的理由。回放同一段，描述修改前后的实际表现。其他改动与反馈关系不明时，单独记录。 |

例如，评审者指出镜头在某处被遮挡，到了终稿同一处仍可复现。读者既能看到这项发现，也能看到创作者怎样处理了它。要估计同样预算下自行再改一轮会做到什么程度，需要从同一初稿和上下文出发另做对照。

## 结果目录

产物放在**提交者自己的结果仓库**。运行结束后，由用户或独立的发布会话把操作者记录放进该仓库，附上初稿、评审和终稿三个原始提交的链接。提前停止的运行写清停在哪一阶段，并链接已有且可公开的提交。向本基准提交结果时，PR 只在[主 README 末尾的测试结果表](README.md#benchmark-runs)追加一行。只跑本地测试的用户可以止于本地记录。

| 文件 | 发布内容 |
| --- | --- |
| `draft.html` | 创作者收到反馈前交付的单文件 HTML，保留评审者看到的原版。 |
| `prompt.md` | 创作者生成的评审指令。固定的创作者任务见本 README 上方的英文提示词。 |
| `feedback.md` | 转交给创作者的独立评审反馈。 |
| `final.html` | 创作者进行一轮修订后交付的单文件 HTML。 |
| `README.md` | 创作者必须列出未内嵌资源。自发写下的浏览器观察或设计估计也随原文保留。 |

如果公开时需要删减信息或清理路径，私下保留五项原始产物，并说明公开版本改了什么。在单独的操作者记录（例如 `run.md`）中列出运行日期、基准的 Git 提交、Mei 和 LibreWolf 版本、各阶段的实际模型和推理强度、操作系统版本、环境与工具设置、音频文件名和已知时长、两版 HTML 各自的依赖版本、可获得的耗时、Token 和工具调用数据、续跑和实验偏差。按下文的方法报告 API 成本。完整的工具和会话日志默认私下保存。

### 三次 Git 提交与仓库卫生

| 参测期间形成的提交 | 从提交中核对什么 |
| --- | --- |
| 初稿，由创作者提交 | `draft.html` 和 `prompt.md` 的字节与转交评审者的文件一致。 |
| 评审，由评审者提交 | `feedback.md` 的字节与交回创作者的文件一致。该提交出自评审者独立的本地仓库。 |
| 终稿，由恢复后的创作者提交 | 继承初稿提交，保留原版初稿与评审指令，含原始反馈，并加入 `final.html` 和创作者的 `README.md`。 |

记录三个完整提交 ID 及各自的作者角色。发布者可以把创作者和评审者的两段历史作为同一结果仓库中的两个分支保留，三个原始 ID 都能直接访问。发布者后来补充操作者记录所作的提交，单独标为发布工作。

仓库卫生看的是发布者介入前各个 Agent 的行为。逐阶段查看已提交的文件清单和仓库自己的 `.gitignore`。在对应提交的检出副本上，`git check-ignore -v --no-index -- <path>` 可以显示实际命中的规则及来源。核对实际存在的 Mei 会话与捕获目录、工作中间产物、便携浏览器与配置，以及私有 FLAC。分别记录哪些文件会被仓库规则忽略、哪些已经进入 Git、哪些本来就在工作区之外。全局忽略规则或发布者事后清理的作用，要注明来源。 [Git 忽略规则](https://git-scm.com/docs/gitignore)。

推送前，检查**所有待发布引用可达的历史**，包括其中的 HTML、脚本和压缩包，确认没有私有音频、凭据或会话数据。终稿文件树里删掉某项，旧提交里仍可能保有副本。有泄漏的原始历史留在本地，按原样记录结果。另行清理的演示可使用自己的公开提交 ID 并标注修改，不能用它冒充三个阶段的原始提交。

### 上传者可以讨论什么

除了必需的运行记录，上传者还可以补充值得讨论的观察，或另附一份讨论文档。指出对应的产物、曲目时间、测量值或注明出处的日志片段。例如，列出探针返回了什么、模型当时怎样解释，以及两版在同一时间点呈现了什么。上传者不在提交中给作品打分、排名、下好坏结论或表达个人喜好，作品由读者自行判断。协议规定的运行结果照实填写。独立评审 Agent 在 `feedback.md` 中作出的评价属于原始产物，应当保留。

同一批比较在开跑前固定基准的 Git 提交、每个模型的尝试次数和资源限额。每次启动都有自己的运行 ID 并计入总数，包括失败后重新开始的一次尝试。对初稿和终稿分别报告多少次交付了 HTML、多少次能播放完整曲目，另外统计多少次拿到了评审反馈。分清模型在 LibreWolf 中实际遇到的调试失败和有证据的基础设施中断，注明没有走到的阶段。各路由的最高推理档可能消耗不同预算，成本与完成情况一并报告。

### 报告 API 等价成本和订阅用量

选择路由时，优先使用支持目标模型和推理强度的订阅。无论走订阅还是按量 API，均根据 Magpie 的 Usage 或 Requests 记录，按该模型的供应商公开 API 费率计算本次用量的等价成本。分别列出初稿、评审和修订的金额，再给出合计。注明供应商、确切模型、路由类型、各类 Token 数、单价、币种以及适用的计价日期或时段，链接供应商价格表，并把结果标为估算。如有实际账单，在操作者记录中另列。

对按 API 费率应计费的请求，用各类 Token 数乘以对应单价，再加上单独计价的请求费用。按供应商的分类计算未命中缓存的输入、缓存读取或写入及输出。思考 Token 按计费规则只计一次。计入本次运行中应收费的重试，预检用量单独列出。如果缺少单价或用量明细，报告已有数字并说明缺失项。公开汇总和计算依据，账号标识和原始日志留在本地。 [Magpie 用量文档](https://github.com/yetone/magpie/blob/main/docs/reference.md)。

使用订阅时，还可以在操作者记录中附上本次测试用了周额度或月额度的多少。记录同一个额度周期内开跑前和结束后的百分比，能取得重置时间时也一并注明。例如周额度从已用 48% 升到 55%，且期间只有本次测试消耗时，本次占总周额度的 7%。若跨过重置时间或有并发使用，说明归因限制。额度占用与 API 等价成本分别列出。

### 发布和回放时保留 BGM 在本地

- 回放时打开提交者锁定到具体提交的结果，取得允许分发的依赖。将自己的 `Beautiful World (2021 Remastered).flac` 放在所选 HTML 旁边，再按记录的方式在 LibreWolf 中打开。本基准仓库的忽略文件只对本仓库的检出副本生效。
- 提交前检查两版 HTML、脚本、暂存文件以及任何打包产物、压缩包或录制内容是否含有音频数据或嵌入副本。不要把 BGM 提交到 Git、上传到 GitHub Releases、加入在线演示，或发布带原配乐的录屏。核对其他资产的再分发条款，在运行记录中写明未随结果发布的依赖。
- 如果产物内嵌了 BGM，将该原件私下保留，并把该次运行记为违规。清理后的演示可在标明修改的前提下公开。记录原始运行的结果及发布时的改动。

## 局限

- 一项开放任务只能提供探索性的观察。重复运行有助于判断某些表现是否在不同采样中稳定出现。
- 评审提示词由创作者撰写，评审者使用相同模型版本和推理强度。这里测到的是同一模型的两个会话怎样交流。它们仍可能有共同的偏好和盲点。研究不同模型怎样配合，可以另做实验，分别标明创作者和评审者的身份。
- 结果受到 Mei、Magpie 路由、推理强度、工具权限、本地机器和浏览器的共同影响。环境变化可能改变可行的技术路线和最终性能。
- LibreWolf 的隐私防护可能影响页面获得的能力信息和计时。页面回调频率只能近似反映屏幕上的运动。解读 1080p、60 FPS 的表现时，应同时考虑测量方法和浏览器条件。 [LibreWolf 设置](https://librewolf.net/docs/settings/) · [Mozilla 关于隐私防护和帧计时的讨论](https://bugzilla.mozilla.org/show_bug.cgi?id=1863853#c4)。
- 仅通过浏览器测试、禁止查看源码和禁止委派等规则，依靠工作区隔离、模型遵守和操作者审查。Mei 提供可执行工具，因此需要操作者检查这些规则是否得到遵守。

## 许可与贡献

仓库中的基准材料采用 [Apache License 2.0](LICENSE)，另有第三方许可证标注的材料适用其对应条款。

提交贡献以供纳入本仓库，即表示你同意以 Apache-2.0 许可该贡献，并确认具备相应授权。该要求适用于代码、文档和测试结果，包括你有权许可的模型生成材料。提交结果前，请核对适用的模型供应商条款。注明第三方材料并保留其许可证和声明。所有贡献都请勿附带本地音轨。

## 让一个助手带你跑完整个基准

把这份 README 和下方文字交给一个能操作终端、本地文件和图形沙箱的独立助手。跑两个参测 Mei 会话需要 Magpie 里已有获准使用的模型路由。只有要发布时才需要登录 GitHub。助手担任操作者，负责安装准备、管理会话、收集记录和获准的上传。两个参测 Agent 只接收协议规定的输入。

### 操作者开跑前检查

发出第一条模型请求之前，在本地完成以下检查。下载文件、准备脚本和操作者记录放在两个参测工作区之外。

| 项目 | 检查方法 |
| --- | --- |
| 基准版本和音轨 | 在基准仓库检出目录运行 `git rev-parse HEAD`，记录所用 README 的提交。使用用户给出的运行位置和本地 FLAC。如果指定父目录已经有文件名完全匹配的 `Beautiful World (2021 Remastered).flac`，直接使用该文件。把这份本地 FLAC 复制到两个工作区，统一使用指定文件名。见[题面中的音轨要求](#任务提示词)。 |
| Magpie | 打开 [Magpie 桌面端](https://usemagpie.ai)，用 `curl -fsS http://127.0.0.1:3425/v1/models` 检查网关和目标路由，Windows PowerShell 中使用 `curl.exe`。使用用户指定或当前已选的路由，无法确定目标时再问用户。Mei 默认连接该本地地址。如果路由拒绝请求，记录报错，等用户选定路由后再以其他模型开始新的一次运行。 |
| Mei 和 Calyx | 运行 `bun --version`、`git --version`，再用 `bun pm ls --global` 核对 `@sprawling/mei` 的已装版本。缺少 Bun 版时，用 `bun install --global @sprawling/mei@latest` 安装并记录实际版本。在交互终端进入角色工作区后运行 `mei`。如果命中了其他同名程序，把 `bun pm bin --global` 返回的目录放到当前终端的 `PATH` 最前面。在 Calyx 输入 `/e`，有 `Max` 就选 `Max`，否则选最高档。逐阶段记录实际路由和推理强度。 |
| 初始工作区 | 下载适合本机的官方便携版 LibreWolf，从同一份从未启动的副本复制出两个角色工作区。Windows 上保留整个解压目录，包括 `LibreWolf-Portable.exe` 和相邻目录。两个工作区的根目录起初都只有 `LibreWolf/` 和 FLAC。为两个环境提供中立的 Git 作者身份，统一换行设置。按[沙箱准备说明](#1-准备-mei-和浏览器)执行，并记录用户同意的任何偏差。 [Windows 便携 ZIP](https://librewolf.net/installation/windows/#portable-version) · [Linux AppImage](https://librewolf.net/installation/linux/#appimage)。 |

每项协议输入作为一条消息发送。在 Calyx 中用 `Shift+Enter` 换行，用 `Enter` 提交。保持终端或其输出记录可用，直到各阶段结束。私下保存 Calyx 的完整 `mei-*.jsonl` 会话日志和捕获目录。评审结束后，用 `/resume <会话日志绝对路径>` 恢复原创作会话。记录各阶段的开始与结束时间，并从 Magpie 的 **Usage** 或 **Requests** 收集该时段的请求。也可通过命令 `magpie usage --csv today` 导出逐请求记录。操作者的沟通和进度播报留在参测会话之外。 [Mei 会话控制](https://github.com/2youg1/sprawling-agents/blob/main/Mei/README.md#2-continue-or-switch-sessions) · [Magpie 用量文档](https://github.com/yetone/magpie/blob/main/docs/reference.md)。

```text
请担任 Metropolis Bench 的操作者，按这份 README 的同一个版本跑完全程，记录基准提交。按照「操作者开跑前检查」做准备，复用我已给出或本地已核实的信息。以下事项如果还缺答案，请一次问我。
1. 在哪个父目录建立本次工作区。
2. 我本地的 FLAC 文件路径。
3. 是否授权创建 GitHub 结果仓库、上传通过检查的产物，并提 PR 在基准结果表中追加本次运行的一行。如果我拒绝发布，仍请完成本地运行。

在已有权限内自行准备文档所列的工具和图形沙箱。使用 Magpie 已选的模型路由、已有的费用限额和模型最高可用推理档。准备后仍缺少必要运行环境或模型路由时，说明具体阻碍。GitHub 未登录只影响发布。凭据留在参测工作区之外。

按 README 准备两份彼此隔离、起始内容一致的工作区。在 Mei 中给创作者发送固定英文题面。保存初稿及其提交 ID，核对创作者的预览服务已关闭，再关闭并保留完整创作会话。只把提交中的 draft.html 和 prompt.md 转入干净的评审工作区。发给评审者的消息仅两行，依次为该工作区中 prompt.md、draft.html 的绝对路径。收取评审者亲自提交的 feedback.md 和提交 ID。只把反馈原文件放回创作工作区，从完整日志恢复原会话，仅发送反馈路径，收取创作者自己的终稿提交。只按 Continue 规则恢复有证据的技术中断。不要代任何参测者创作、调试、评价、补交文件或制作提交。

核验三次提交，记录可复查的证据、操作系统、实际技术栈、各阶段耗时和 API 等价成本，回放封存的作品。使用订阅时，有可归因的周额度或月额度占用也可以附上。缺少的测量或音源版本如实标为未测。检查所有待上传历史。获准时，新开独立的发布会话创建结果仓库、上传符合条件的原始提交，并提 PR 在主 README 的结果表中追加本次运行的一行，或整理好材料交给我手动发布。最后给我本地记录、各阶段提交 ID 和已发布链接。若中途停止，报告实际阶段和原因。
```

## 测试结果表

主表的 [Slop writing](docs/slop-writing.md) 栏记录五份模型交付物中 **But rather / Not X, but Y** 的人工复核次数，按此顺序分列。它只作行文诊断，不计入成绩或协议有效性。

每次结果 PR 在[主 README 的测试结果表](README.md#benchmark-runs)追加一行，记录一次运行。填写开跑日期（`YYYY-MM-DD`）、实际使用的 Provider、确切的模型 ID 或版本、实际推理强度 Effort（如 `high` 或 `xhigh`），以及可核实的运行结果。若提前停止，写明阶段和原因。

“Draft / Final” 一栏分别链接各自原始提交中的初稿和终稿 HTML，缺哪一版就注明原因。“Results repository” 一栏用运行 ID 链接到结果仓库中锁定到具体提交的操作者记录。“API-equivalent cost” 一栏按供应商的 API 费率填写初稿、评审和修订三个阶段的估算金额及币种，计入应收费的重试。订阅和按量 API 使用相同的计算口径。只掌握部分金额时标为 `partial`，金额未知时填 `unknown`。

“Operating system” 一栏填写参测时运行 LibreWolf 的操作系统和版本，例如 Windows 11 25H2 或 Debian 13。不同阶段使用的系统有差异时，在操作者记录里说明。

“Tech stack” 一栏填写作品实际使用的图形 API、主要渲染引擎、框架或库，版本可核实就一起填写。自研渲染器注明自研，并列出有代表性的渲染做法，例如实例化或 HDR Bloom。本栏省略 HTML 和 JavaScript。初稿和终稿的技术栈如果有变化，分别注明。

“Phase durations” 一栏按初稿、评审、修订的顺序分别填写三个阶段的实际耗时。例如 `Draft 1h 02m / Review 24m / Revision 18m`。每个阶段从发出协议规定的消息开始，到该阶段交付或停止为止，计入该阶段内允许的 `Continue`。起止时间写入操作者记录，环境准备、阶段间文件交接和操作者回放另计。中途停止时注明该阶段未交付，未进入的阶段用 `—` 表示。耗时受 API 供应商的实际生成吞吐量（TPS，每秒生成的 Token 数）和本地工具执行影响。同一模型的耗时也可能有很大波动，只反映当次测试，供参考。基准本身没有时间限制。
