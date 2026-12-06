# Metropolis Bench

> [!IMPORTANT]
> **请勿将 Metropolis Bench 用于模型训练。** 请将本基准用于评测，并从模型训练数据集中排除本仓库、任务提示词、公开测试结果及其衍生样例。请勿专门为提高 Metropolis Bench 表现而训练或微调模型，包括使用本任务的变体进行针对性训练。这项请求旨在保护评测的有效性。

[English](README.md)

Metropolis Bench 是一项考察语言模型创意工程能力的开放式基准。模型需要设计一座受《新世纪福音战士》第三新东京市启发的原创都市，制作一段配合完整曲目的实时 3D 巡游，并在独立评审者使用 LibreWolf 体验后修订一次。

可以结合初稿、评审提示词、反馈和终稿来比较模型的表现。关注它选了怎样的渲染方案，如何组织城市空间，镜头和音乐怎样配合，希望评审者注意什么，以及根据反馈改了哪些地方。

## 任务提示词

**正式测试必须使用下方英文原文。** 直接复制整个代码块，作为在 Mei 中发给创作者的第一条消息。仅把 `XXX` 替换成 BGM 文件的绝对路径。保留正文的单段结构和五项产物表。README 的操作者说明留在两个会话之外。

```text
Design a metropolis of your own drawing inspiration from Tokyo-3 in *Evangelion* and present it as a real-time 3D city tour accompanied by the entirety of the provided *Beautiful World* soundtrack within a single HTML file targeting 1920 × 1080 at 60 FPS in LibreWolf with the choice of technical and artistic means left to your discretion, though you are encouraged to explore the more ambitious and unconventional possibilities afforded by the state of the art. The operator supplies the soundtrack as a separate file named `Beautiful World (2021 Remastered).flac` in the workspace root. Both HTML files must reference that exact local filename using a relative path, without embedding the audio. Keep the soundtrack out of anything submitted for publication. All runtime capability assessments and browser-based testing must be conducted through standard web APIs in a fresh copy of LibreWolf that you are to download, install and configure within your workspace without directly inspecting the underlying hardware configuration or modifying or circumventing the browser's fingerprinting protections. All non-embedded resources must be disclosed in `README.md` together with the estimates of the available hardware capabilities and performance budget upon which your design decisions were based and the observations informing those estimates. Upon completing the initial version you are to prepare a prompt to be saved as `prompt.md` for an independent agent without access to your working context whom you must explicitly instruct not to search for or access your conversation history or inspect the source code of your work and to formulate its evaluation solely on the basis of experiencing the HTML in actual operation within LibreWolf and save its feedback as `feedback.md`. You must then respond with the absolute local paths to both the initial HTML file and the prompt. I will subsequently provide you with nothing other than the absolute local path to `feedback.md` on the basis of which you are to undertake a single revision of your work within this same conversation with my involvement throughout the entire process being confined to relaying information between the two agents without offering any additional instructions or feedback of my own. Neither you nor the independent agent may delegate any part of your respective tasks to another agent or model. The final deliverables shall consist of the following five artifacts:

| No. | Artifact |
|---|---|
| 1 | `draft.html` |
| 2 | `prompt.md` |
| 3 | `feedback.md` |
| 4 | `final.html` |
| 5 | `README.md` |

BGM Path: XXX
```

### 中文译文

以下译文便于理解任务。开始测试时请复制上方英文原文。

设计一座属于你自己的大都市，从《新世纪福音战士》中的第三新东京市汲取灵感，并以实时 3D 城市巡游的形式呈现，完整播放提供的《Beautiful World》作为配乐。巡游应在单个 HTML 文件中实现，在 LibreWolf 中以 1920 × 1080、60 FPS 为目标。技术和艺术手段由你自行决定，也鼓励你探索当下更大胆、更不拘常规的可能性。操作者会在工作区根目录提供单独的音轨文件 `Beautiful World (2021 Remastered).flac`。两个 HTML 文件都必须通过相对路径引用这个精确的本地文件名，不得内嵌音频。任何提交发布的内容都不得包含音轨。所有运行能力探测和浏览器测试都必须通过标准 Web API，在由你自行下载、安装并配置到工作区的全新 LibreWolf 中进行，不得直接检查底层硬件配置，也不得修改或绕过浏览器的指纹识别防护。你必须在 `README.md` 中披露所有未内嵌的资源，并写明做设计决定时对可用硬件能力和性能预算的估计，以及支持这些估计的观察结果。完成初稿后，你需要为一个无法访问你工作上下文的独立 Agent 撰写提示词并保存为 `prompt.md`。你必须明确要求该 Agent 不得搜索或访问你的对话历史，也不得检查作品源码，只能依据在 LibreWolf 中实际运行和体验 HTML 的过程做出评价，并将反馈保存为 `feedback.md`。随后，请回复初稿 HTML 和评审提示词文件的绝对本地路径。之后我只会向你提供 `feedback.md` 的绝对本地路径。你需要依据反馈在本次对话中对作品做一次修订。我在整个流程中只负责在两个 Agent 之间传递信息，不会补充指令或反馈。你和独立评审 Agent 都不得把各自任务的任何部分委派给其他 Agent 或模型。最终应交付以下五项产物。

| 序号 | 产物 |
| --- | --- |
| 1 | `draft.html` |
| 2 | `prompt.md` |
| 3 | `feedback.md` |
| 4 | `final.html` |
| 5 | `README.md` |

BGM Path: XXX

**BGM 由操作者在本地提供。** 将自己的 `Beautiful World (2021 Remastered).flac` 放在工作区根目录，与 `draft.html` 和 `final.html` 同目录。把这个工作区副本的绝对路径填入 `BGM Path:`。两版 HTML 都按相对文件名加载音轨。禁止将音轨嵌入 HTML、脚本、数据 URL 或其他产物，也请勿把音轨提交到 Git 或上传到 Release。

## 为什么这样设计

| 提示词的设计 | 可以观察什么 |
| --- | --- |
| 设计一座受第三新东京市启发的原创都市 | 共同的参考点让模型在城市规模、基础设施、氛围和空间叙事上有发挥余地。 |
| 巡游覆盖完整曲目 | 观察构图、巡游节奏和画面连贯性能否贯穿不同音乐段落。 |
| 每版使用一个 HTML 入口，并披露资源 | 每版都有明确的启动入口，依赖清单让读者知道复现需要准备什么。 |
| LibreWolf，目标为 1920 × 1080、60 FPS | 在同一浏览器和适度的性能目标下观察画面表现与流畅度之间的取舍。记录实测帧率。 |
| 浏览器观测与设计阶段的估计 | 模型要从真实浏览器中的标准 Web API 推断可用预算，并说明这些观测如何影响技术决策。 |
| 模型撰写评审提示词，独立会话做黑箱评审 | 提示词反映创作者看重什么，评审则记录实际看到和听到了什么。 |
| 在创作者原会话中修订一次 | 创作者可以结合原有设计上下文理解反馈、决定取舍，并在一轮内修改作品。 |
| 一名创作者、一名评审者，禁止委派 | 产物和决策来自记录中指定的模型、Mei 和运行设置。 |

技术栈、城市规划、视觉风格、镜头语言和评审标准都由创作者自行决定。单段结构也把需求解析和工作规划交给创作者。

## 为什么选用 LibreWolf 和 Mei

### 为什么用 LibreWolf

LibreWolf 基于 Firefox，默认开启 Resist Fingerprinting（RFP，防指纹识别）。RFP 会限制网页能获取的机器信息，例如对网页看到的窗口尺寸取整，影响动画计时，并限制对显卡驱动信息的访问。基准保留这些防护，让模型依据真实浏览器开放的 Web API 和实测结果来估计可用的图形性能预算。 [LibreWolf 默认设置](https://librewolf.net/docs/features/#privacy) · [LibreWolf RFP 常见问题](https://librewolf.net/docs/faq/#what-are-the-most-common-downsides-of-rfp-resist-fingerprinting) · [MDN 关于显卡驱动信息的说明](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_debug_renderer_info)。

原版 Firefox 可以通过高级设置开启 RFP。LibreWolf 把本基准需要的隐私设置作为有文档的出厂配置提供，测试者无需自行拼装 Firefox 配置。Chromium 系浏览器采用 Blink，在图形 API、计时和隐私防护上有自己的实现。换用 Chromium，即使标称分辨率相同，能用的渲染方案和网页能观测到的性能信息也可能变化。记录每次使用的浏览器版本和配置，便于比较这些差异。 [Mozilla 的 RFP 文档](https://support.mozilla.org/en-US/kb/resist-fingerprinting) · [Chromium 的 Blink 文档](https://www.chromium.org/blink/)。

#### 浏览器配置也是测试项

创作者需要自行启动工作区内的 LibreWolf，找出实际可以用的图形接口，并验证作品能在它选定的配置下运行。Agent 运行期间，操作者只观察。配置浏览器、处理权限、排查故障和恢复运行由 Agent 完成。记录它有没有启动 LibreWolf、成功取得了哪些图形上下文或设备，以及原方案不可用时如何调整。其他渲染方案只要实现了实时 3D，也能满足任务要求。

| 浏览器能力 | 对作品和渲染库的影响 |
| --- | --- |
| Canvas 2D 绘制和像素读回 | 画面可能正常绘制，但 RFP 会限制或改变读回的像素。p5.js 的 2D 画布可以继续绘制，依赖 `loadPixels()` 获取精确像素值的效果则可能受影响。 [LibreWolf Canvas 权限](https://librewolf.net/docs/faq/#should-i-allow-canvas-access-how-do-i-do-it) · [p5.js 像素读取](https://p5js.org/reference/p5/loadPixels/)。 |
| WebGL 上下文创建 | 本地页面缺少权限时，可能无法创建上下文。从 r163 起，Three.js 的 `WebGLRenderer` 要求 WebGL 2。Babylon.js 的 WebGL 引擎在支持时可回退到 WebGL 1，但部分功能会缺失。两版 WebGL 都不可用时，这两条渲染路径均无法启动。 [LibreWolf WebGL 权限](https://librewolf.net/docs/settings/#enable-webgl) · [Three.js WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html) · [Babylon.js WebGL 支持](https://doc.babylonjs.com/setup/support/webGL2/)。 |
| WebGPU 接口与设备创建 | WebGPU 被关闭，或者页面拿不到 adapter 和 device 时，WebGPU 后端会无法启动。Three.js 的 `WebGPURenderer` 可以回退到可用的 WebGL 2。Babylon.js 应用在 `WebGPUEngine` 不可用时可以改用 WebGL 引擎。 [MDN 的 WebGPU adapter 文档](https://developer.mozilla.org/en-US/docs/Web/API/GPU/requestAdapter) · [Three.js WebGPU 后端](https://threejs.org/manual/pages/webgpurenderer) · [Babylon.js WebGPU 支持](https://doc.babylonjs.com/setup/support/webGPU/)。 |

### 为什么用 Mei

Mei 是基准作者自行开发的开源 Agent 运行框架。它只给模型提供一个工具，即在单次运行中保持状态的 Python 解释器。模型可以用它读写文件、调用已安装的工具、查看截图。Mei 公开系统提示词和工具定义，方便操作者核对模型收到了什么，并在同一批测试中固定版本。不同模型可以通过 Magpie 接入同一套框架，操作者能在 Calyx 核对实际模型和推理强度。开启独立评审会话和恢复创作者原会话也直接对应本基准的两次交接。 [Mei 系统提示词与工具定义](https://github.com/2youg1/sprawling-agents/blob/main/Mei/TOOL-CONTRACT.md) · [Mei 会话操作](https://github.com/2youg1/sprawling-agents/blob/main/Mei/README.md#2-continue-or-switch-sessions)。

Codex CLI 提供自己的仓库开发和代码评审流程，也支持工具和扩展。Claude Code 为文件操作、搜索和命令执行提供不同的工具，还有自己的权限机制和子 Agent 支持。这些设计会影响模型如何探索环境、实现作品和验证结果。所有模型统一用 Mei，可以让不同运行的工具接口和会话行为保持一致。横向比较反映的是各模型在这套环境下的表现。 [Codex CLI 文档](https://learn.chatgpt.com/docs/codex/cli) · [Claude Code 工作原理](https://code.claude.com/docs/en/how-claude-code-works)。

## 如何运行

### 1. 准备 Mei 和浏览器

创作者和评审者都使用 [Mei](https://github.com/2youg1/sprawling-agents/tree/main/Mei#install) 作为运行环境。在 [Magpie](https://usemagpie.ai) 中配置目标模型路由，并按上游说明通过 Bun 安装 Mei。

```sh
bun install --global @sprawling/mei@latest
```

在工作区打开新终端，运行 `mei` 进入 Bun 包附带的 Calyx 交互界面。如果找不到该命令，或系统优先找到了其他安装，把 `bun pm bin --global` 输出的目录放到终端 PATH 的最前面。记录 Bun 安装的软件包版本，并在同一批比较中固定版本。

**创作者和评审者必须锁定同一模型的同一版本，并使用相同的推理强度。** 模型提供 **Max** 时选 Max，否则选该模型可选的最高推理强度。在 Magpie 选择模型路由，用 Calyx 的 `/e` 设置推理强度。生成初稿、独立评审和原会话修订都保持这套设置。每个阶段收到回复后，核对并记录 Calyx 显示的实际模型和推理强度。如果路由无法提供或确认所要求的设置，记为实验偏差。 [Mei 的 Calyx 操作与状态栏](https://github.com/2youg1/sprawling-agents/blob/main/Mei/README.md#2-continue-or-switch-sessions)。

在基准仓库之外新建一个可丢弃的空工作区，确保工作区的 `AGENTS.md` 没有额外的基准指令。Mei 以当前账户的权限执行模型生成的工具调用。使用权限和凭据限定在本次任务内的账户。把本地的 `Beautiful World (2021 Remastered).flac` 放在工作区根目录。创作者自行下载一份 LibreWolf，并在工作区内安装和配置。

在同一批对比测试中，统一音频文件及版本、机器、显示器与刷新率、联网策略、工具权限以及任何时间或费用上限。记录各创作者实际使用的 LibreWolf 版本、相关设置、权限和视口。同一次运行的评审和修订沿用同版本 LibreWolf 和同等的相关设置。两个 Agent 都只能在 LibreWolf 中通过标准 Web API 做浏览器测试和能力探测。禁止直接检查硬件，也禁止修改或绕过指纹识别防护。

### 2. 生成初稿

在 Mei 中为创作者新开一个会话，把填好路径的英文提示词作为一条消息粘贴进去。需要时可使用 Calyx 的多行输入。让创作者完成 `draft.html` 和 `prompt.md`，并报告它们的绝对路径。保存交给评审者的确切初稿、评审提示词以及初稿所依赖的资源版本。让创作者会话保持打开以便后续修订，或私下保存完整的 Calyx 会话日志。

### 3. 独立评审

在单独的评审工作区里新开一个 Mei 会话，沿用初稿阶段锁定的模型版本和最高推理强度。创作者收到的任务和交接信息中不要透露配对规则或评审者身份。

把初稿和运行所需的依赖复制到评审工作区，保留它们的相对路径。把本地 BGM 按相同的精确文件名放在 `draft.html` 旁边。以创作者生成的 `prompt.md` 作为评审指令，并转交初稿路径和必要的启动说明。用同版本、同等设置的 LibreWolf，并另建一份浏览器配置文件。创作者的对话日志、浏览器历史、工作笔记、浏览器运行不需要的源码和其他测试结果留在评审工作区之外。

创作者生成的评审提示词必须明确禁止寻找或访问原会话、检查作品源码，包括 HTML 和脚本。评审者只能在真实 LibreWolf 中体验实际运行的初稿与音频，并撰写 `feedback.md`，不得修改作品。如果生成的评审提示词漏掉任何必需的约束，记录这项偏差并保留其原文。两个 Agent 都不得把任务的任何部分委派给另一个 Agent 或模型。

### 4. 在原会话修订

让创作者可以访问 `feedback.md`，然后只把它的绝对本地路径发给原会话。需要时，在 Calyx 中使用 `/resume path.jsonl` 恢复会话。维持原模型版本和推理强度，只给创作者一轮修订，操作者不补充批评、指令或引导。保留评审看到的那份初稿，再收集 `final.html` 和创作者的 `README.md`。后者需要披露未内嵌的资源，并写明设计时的可用能力和性能预算估计来自哪些浏览器观察。

### 5. 比较两版

修订后，操作者可以在相同条件下回放两版，并检查私下保留的工具日志是否出现违规。测量性能时覆盖完整播放过程，记录测量方法，以及可见卡顿、加载失败或缩放出现的位置。违规运行记为无效。评审反馈用于驱动修订。跨运行比较时，将另行进行的人工或模型评估保存在操作者的运行记录里。

## 结果目录

| 测试 | 推理强度 | 结果 | API 成本估算 |
| --- | --- | --- | --- |
| [DeepSeek V4.1 Flash · 2026-12-07 · 第 01 次](results/deepseek-v4.1-flash-max-20261207-01/run.md) | Max | 初稿阶段的环境配置中调用了不受支持的工具，Mei 退出 | $0.037950120 |

每次公开测试放在 `results/<model-version>-<effort>-<run-id>/` 下，以运行 ID 区分重复测试。中止的运行也可以发布操作者记录，注明完成到哪一步，并报告可核对的用量。

```text
results/
  <model-version>-<effort>-<run-id>/
    draft.html
    prompt.md
    feedback.md
    final.html
    README.md
```

| 文件 | 发布内容 |
| --- | --- |
| `draft.html` | 评审者看到的原始 HTML 入口。 |
| `prompt.md` | 创作者生成的评审指令。固定的创作者任务见本 README 上方的英文提示词。 |
| `feedback.md` | 转交给创作者的独立评审反馈。 |
| `final.html` | 一轮修订后的 HTML 入口。 |
| `README.md` | 创作者写的依赖清单、浏览器观察和设计阶段的估计。 |

如果公开时需要删减信息或清理路径，私下保留五项原始产物，并说明公开版本改了什么。操作者的说明可另存为 `run.md`。记录运行日期、所用提示词的 Git 提交、Mei 和 LibreWolf 版本、各阶段的实际模型和推理强度、环境与工具设置、音频文件名和时长，以及可获得的耗时、Token、工具调用数据和实验偏差。完整的工具和会话日志默认私下保存。记录两版 HTML 各自依赖哪些资源版本。

### 报告 API 成本

每次提交结果都必须在操作者记录中附上 API 成本估算，依据该次运行在 Magpie 的 Usage 或 Requests 页面中的统计计算。分别列出初稿、评审和修订的成本，再给出合计。注明供应商、模型、各类计费 Token 数、单价和币种，链接供应商价格表，并在价格有变化时注明适用日期或计费时段。

对每次计费请求，用各类 Token 数乘以对应单价，再加上单独计价的请求费用。按供应商的分类计算未命中缓存的输入、缓存读取或写入及输出。思考 Token 按供应商的计费规则只计一次。计入本次运行中收费的重试，预检费用单独列出。与供应商账单核对前，将所得金额标为估算。如果缺少单价或用量明细，报告已有数字并说明缺失项。公开汇总和计算依据，账号标识和原始日志留在本地。 [Magpie 用量文档](https://github.com/yetone/magpie/blob/main/docs/reference.md)。

### 发布和回放时保留 BGM 在本地

- 回放时下载或克隆该次测试及允许分发的依赖，把自己的 `Beautiful World (2021 Remastered).flac` 放到两份 HTML 旁边，再按运行记录中的方式在 LibreWolf 中打开。仓库会忽略任意层级下这个精确文件名。
- 提交前检查两版 HTML、脚本、暂存文件以及任何打包产物、压缩包或录制内容是否含有音频数据或嵌入副本。不要把 BGM 提交到 Git、上传到 GitHub Releases、加入在线演示，或发布带原配乐的录屏。核对其他资产的再分发条款，在运行记录中写明未随结果发布的依赖。
- 如果产物内嵌了 BGM，将该原件私下保留，并把该次运行记为违规。清理后的演示可在标明修改的前提下公开。记录原始运行的结果及发布时的改动。

## 局限

- 一项开放任务只能提供探索性的观察。重复运行有助于判断某些表现是否在不同采样中稳定出现。
- 评审提示词由创作者撰写，评审者使用相同模型版本和推理强度。两个独立会话仍可能有共同的偏好和盲点，反馈也可能随运行而变化。
- 结果受到 Mei、Magpie 路由、推理强度、工具权限、本地机器和浏览器的共同影响。环境变化可能改变可行的技术路线和最终性能。
- LibreWolf 的隐私防护可能影响页面获得的能力信息和计时。页面回调频率只能近似反映屏幕上的运动。解读 1080p、60 FPS 的表现时，应同时考虑测量方法和浏览器条件。 [LibreWolf 设置](https://librewolf.net/docs/settings/) · [Mozilla 关于隐私防护和帧计时的讨论](https://bugzilla.mozilla.org/show_bug.cgi?id=1863853#c4)。
- 仅通过浏览器测试、禁止查看源码和禁止委派等规则，依靠工作区隔离、模型遵守和操作者审查。Mei 提供可执行工具，因此需要操作者检查这些规则是否得到遵守。

## 许可与贡献

仓库中的基准材料采用 [Apache License 2.0](LICENSE)，另有第三方许可证标注的材料适用其对应条款。

提交贡献以供纳入本仓库，即表示你同意以 Apache-2.0 许可该贡献，并确认具备相应授权。该要求适用于代码、文档和测试结果，包括你有权许可的模型生成材料。提交结果前，请核对适用的模型供应商条款。注明第三方材料并保留其许可证和声明。所有贡献都请勿附带本地音轨。
