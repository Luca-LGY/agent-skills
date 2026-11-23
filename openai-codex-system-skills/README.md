# OpenAI 系统技能（配合 Codex 使用）

这里存的是 Codex `0.171.0-alpha.13` 自带的六个系统技能。文件与该版本的 [OpenAI 官方源码](https://github.com/openai/codex/tree/581161ab41e643d942e1e1b5f561034060bf18e3/codex-rs/skills/src/assets/samples) 一致。授权见 [LICENSE](LICENSE) 与 [NOTICE](NOTICE)。

平时用 Codex，优先使用当前版本自带的技能，留这里的副本作备份。用其他 Agent，优先选它自己的同类技能。需要借用这里的工作流程时，可以先查看对应的 `SKILL.md)，再确认目标环境是否提供它要调用的工具。

| 技能 | 用途与依赖 |
| --- | --- |
| [Create Statusline](create-statusline/) | 创建 Codex CLI 状态栏，需要 Codex 的状态栏扩展。示例脚本使用 Python。 |
| [Image Gen](imagegen/) | 生成、编辑图片，优先调用 Codex 的 `image_gen`。附带的命令行脚本需要 OpenAI API 访问与相应的 Python 依赖。 |
| [OpenAI Docs](openai-docs/) | 查 OpenAI、Codex 和 ChatGPT Work 的文档。默认工作流优先用 Codex 本地信息和官方文档工具，部分辅助脚本用 Node.js。 |
| [Review Agent](review-agent/) | 审查 Git 改动。审阅方法可阅读参考，调用方式和输出约定按 Codex 的审查流程设计。 |
| [Skill Creator](skill-creator/) | 创建、更新和校验技能。通用说明可借用，配置模板包含 Codex 的 `agents/openai.yaml`，部分脚本需要 Python 和 PyYAML。 |
| [Skill Installer](skill-installer/) | 从 GitHub 获取技能并安装到 Codex 的技能目录。其他 Agent 应使用自己的安装方式和目录。 |
