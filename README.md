# Agent Skills

按需选择 `skills/` 下的技能，用当前 Agent 支持的方式安装对应目录。各技能的入口是 `SKILL.md`，复制时一并保留同目录的脚本、参考文件和许可证。已经有同类技能时，可以优先用当前 Agent 自带的版本。

## 日常技能

| 技能 | 用途 | 运行条件 |
| --- | --- | --- |
| [Find Skills](skills/find-skills/) | 查找和安装 Agent Skills | 使用 `npx skills`，需要 Node.js 与网络 |
| [佳明运动周复盘](skills/garmin-weekly-review/) | 结合训练与恢复情况做周复盘，给下周建议 | 读取已授权的 Garmin 数据、运动档案或导出文件 |
| [Lecture Explainer](skills/lecture-explainer/) | 按课件页码解释概念、公式和例题 | 需要能读取课件，可配合 Pptx 或环境自带的课件工具 |
| [Life Decision Guide](skills/life-decision-guide/) | 查《高性价比人生指南》原文辅助决策 | 需要能读取指南原文 |
| [Playwright Best Practices](skills/playwright-best-practices/) | 写、调试和维护 Playwright 测试 | 运行测试时需要项目配置的 Playwright 环境 |
| [Pptx](skills/pptx/) | 读取、创建和编辑 PowerPoint | 按操作选择 Python、Node.js、LibreOffice 等依赖，详见技能说明 |
| [科学计算法](skills/scientific-computing-homework/) | 核对科学计算作业要求，提供双语解答、代码和运行结果 | 需要编程或导出文件时，使用题面指定的运行和生成环境 |
| [SolidWorks 中文图解](skills/solidworks-pdf-guide/) | 把 SolidWorks 题图或作业 PDF 做成逐点击的中文建模图解 | 导出 PDF 需要 Python、ReportLab、Pillow、fontTools 和可用的中文字体 |
| [Vps-搭建](skills/vps-vpn-setup/) | 在新 VPS 复建 VPN 节点，配置域名和 CDN 并完成客户端实测 | 需获授权的 VPS SSH，域名与 CDN 使用相应账号 |
| [Vps-运维](skills/vps-ops/) | 巡检已有 VPS，排查线路、续期、备份和升级 | 需获授权的主机或服务访问，按任务选择只读或维护 |
| [Web Design Guidelines](skills/web-design-guidelines/) | 按 Vercel 的 Web 界面准则审查 UI | 需要能读取项目文件和联网获取准则 |

## 剪辑准备

本栏汇总正式进入剪辑软件前的素材整理、大硬盘盘点、主线策划与人工审片挑片相关技能，先把上百 GB 原始素材筛成主线与候选池，再交给剪辑工具精剪出片。

| 技能 | 用途 | 运行条件 |
| --- | --- | --- |
| [Vlog Clip Picker（审片挑选器）](skills/vlog-clip-picker/) | 对大体积原始素材（含外接硬盘）做安全盘点、LUT 接触表快筛、人声频段检测与主线策划，一键生成带编号预览串烧与本地离线 HTML 视频挑选器 | 需要 Python 3（零第三方依赖）与 FFmpeg/FFprobe；macOS 自动启用 VideoToolbox 硬件加速 |

## 视频制作技能

本栏汇总编程视频引擎、旅拍/通用动效、BGM 节拍卡点、Freesound 音效选材、口播精剪、剪映草稿导出及云端 GPU 协作等视频制作相关技能（搭配 Editroom MCP、`pyJianYingDraft`、FFmpeg 与 Node.js v22+ 等本地工具按需安装使用）。

| 技能 | 用途 | 运行条件 |
| --- | --- | --- |
| [Video Shotcraft](skills/video-shotcraft/) | 124 张镜头配方卡、150 个 Remotion 动效镜头、BGM 节拍卡点、Freesound 音效选材、动效工作台与剪映草稿导出 | 需要 Node.js、npm、FFmpeg/FFprobe；节拍分析用 `uv` |
| [HyperFrames](skills/hyperframes/) | HTML/CSS/GSAP 编程视频引擎核心规范，制作、编辑与渲染 MP4 视频 | 需要 Node.js >= 22.19 与 FFmpeg；同目录需保留兄弟技能 |
| [HyperFrames CLI](skills/hyperframes-cli/) | HyperFrames 命令行脚手架、帧检查、时间线编辑、预览与渲染 | 依赖 `hyperframes` 技能与 Node.js >= 22.19 |
| [HyperFrames Registry](skills/hyperframes-registry/) | 约 450 个可编辑现成动效组件库（转场、字幕、图表、地图、3D、运镜等） | 依赖 `hyperframes` 技能与 Node.js >= 22.19 |
| [Media Use](skills/media-use/) | 为 HyperFrames 视频获取或生成配乐、音效、配音、转写、抠图与调色外观 | 依赖 `hyperframes` 技能、FFmpeg 及可选本地/云端媒体工具 |
| [Slideshow](skills/slideshow/) | 构建可交互或可演示的 HyperFrames 幻灯片/影集展示 | 依赖 `hyperframes` 技能与 Node.js >= 22.19 |
| [Remotion Best Practices](skills/remotion-best-practices/) | Remotion 官方总路由技能（内含地图航线、多媒体裁剪、字幕、渲染、Studio 等全部 13 项子技能） | 需要 Node.js、npm 与 Remotion 项目环境 |
| [Three.js Earth Render](skills/threejs-earth-render/) | 3D 地球航线飞行动画渲染，适合出发地到目的地的旅拍飞线转场 | 需要 Node.js、Git、Puppeteer 与 FFmpeg |
| [Colorize](skills/colorize/) | 黑白转彩色丁达尔旋焦上色转场，支持照片、视频及 iPhone 实况照片 | 需要 Python/FFmpeg 等本地渲染依赖，详见技能说明 |
| [Remotion 3D Ticker](skills/remotion-3d-ticker/) | 基于 Remotion 的无限循环 3D 照片滚动墙/瀑布流动画 | 需要 Node.js 与 Remotion 项目环境 |
| [Remotion Vinyl Player](skills/remotion-vinyl-player/) | 黑胶唱片机音乐播放器与封面/歌词跑马灯动画 | 需要 Node.js 与 Remotion 项目环境 |
| [Light Spotlight Render](skills/light-spotlight-render/) | 摆动聚光灯扫字开场片名揭示动画（可配置 HTML） | 现代浏览器，导出视频可配合录屏或渲染工具 |
| [Perspective Illusion](skills/perspective-illusion/) | 日式透视错觉风格 3D 推拉变焦与环绕运镜动画 | 需要 Node.js/前端渲染依赖，详见技能说明 |
| [Fisheye Motion](skills/fisheye-motion/) | 屏摄风格鱼眼畸变 + 推镜聚焦 + 高亮标注滑入动画 | 需要 Node.js、Git 与 Remotion |
| [Disney Animation Rule](skills/disney-animation-rule-skill/) | 将迪士尼动画 12 原则用于代码驱动动效的缓动、节奏与质感审查 | 通用设计规范，无额外运行时依赖 |
| [SeeCut](skills/seecut/) | 网感口播自动精剪管线（AI 看片质检、找真证据、HyperFrames 渲染与可选剪映草稿） | 需要 macOS、HyperFrames、FFmpeg、Antigravity CLI（`agy`）等，非商用许可 |
| [Gbro Collage B-Roll](skills/gbro-collage-broll/) | 商业杂志风半调纸拼贴 B-roll 组装动画（三闸门审批 + Gemini Omni Flash 首尾帧） | 需要 Python >= 3.10、FFmpeg、`google-genai` 与 `GEMINI_API_KEY` |
| [Colab Operator](skills/colab-operator/) | 通过 `colab` CLI 调度远程 Google Colab CPU/GPU/TPU（如跑 Real-ESRGAN 视频超分或重计算） | 需要安装 `google-colab-cli` 并完成 Google 账号认证 |

## OpenAI 系统技能

[OpenAI 系统技能（配合 Codex 使用）](openai-codex-system-skills/) 保存 Codex 自带的六项技能。目录说明列出了每项依赖。使用 Codex 时优先使用随当前版本安装的系统技能。

## 第三方来源

第三方技能沿用各自的上游许可，许可证随对应目录保存。

- Find Skills，Vercel，MIT。[上游源码](https://github.com/vercel-labs/skills/tree/57217cf86ba38148a57af9e90d14a4c049558330/skills/find-skills)
- Life Decision Guide，eternity4719，MIT。[上游源码](https://github.com/eternity4719/HowToLiveBetter/tree/a481e6bcd7a1e67bbbd969c69b225286f08ff891/skills/life-decision-guide)
- Playwright Best Practices，Currents，MIT。[上游源码](https://github.com/currents-dev/playwright-best-practices-skill/tree/0b75b5835a87de1fdd202ba965f3bc5a27738fdf/playwright-best-practices)
- Pptx，Anthropic，Apache 2.0。[上游源码](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/pptx)
- Web Design Guidelines，Vercel，MIT。[上游源码](https://github.com/vercel-labs/agent-skills/tree/ba46938889d4e58635362fb8f618e1178ac3ec46/skills/web-design-guidelines) · [许可声明](https://github.com/vercel-labs/agent-skills/blob/ba46938889d4e58635362fb8f618e1178ac3ec46/README.md#license)
- Video Shotcraft，Vincentwei1021，Apache 2.0。[上游源码](https://github.com/Vincentwei1021/video-shotcraft/tree/4f1fa2d735fae349f40500d9b77d4d478cc56609)
- HyperFrames Skills（`hyperframes`、`hyperframes-cli`、`hyperframes-registry`、`media-use`、`slideshow`），HeyGen，Apache 2.0。[上游源码](https://github.com/heygen-com/hyperframes/tree/d08fe46618d13fc455832a078d5573dd4add4aea/skills)
- Remotion Best Practices，Remotion，上游未附单独 LICENSE 文件（Remotion 引擎适用其官方许可）。[上游源码](https://github.com/remotion-dev/skills/tree/10b5cd071dbddba63e0cf14f651a0dea529eae53/skills/remotion-best-practices)
- Vibe Motion Skills（`threejs-earth-render`、`colorize`、`remotion-3d-ticker`、`remotion-vinyl-player`、`light-spotlight-render`、`perspective-illusion`、`fisheye-motion`、`disney-animation-rule-skill`），vibe-motion，上游未附单独 LICENSE 文件。[上游源码](https://github.com/vibe-motion/skills/tree/f558ec411484b7b20893dff0a1d4408dd386044c)
- SeeCut，YeJe-cpu，PolyForm Noncommercial 1.0.0（保留 `LICENSE` 与 `NOTICE`）。[上游源码](https://github.com/YeJe-cpu/SeeCut/tree/b05d7ed27404a064060e0d370402f562b0c0c02e/skill/seecut)
- gbro-collage-broll，pyang5166，MIT。[上游源码](https://github.com/pyang5166/gbro-collage-broll/tree/a1a4ee2e2abf7d44e460026b706d0c72c2cf8a91)
- Colab Operator，Google Colab，Apache 2.0。[上游源码](https://github.com/googlecolab/google-colab-cli/tree/a28eb1b4ffef286daaf5c8b1c6e04af4f20ed02a/skills/colab-operator)
