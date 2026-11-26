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

## OpenAI 系统技能

[OpenAI 系统技能（配合 Codex 使用）](openai-codex-system-skills/) 保存 Codex 自带的六项技能。目录说明列出了每项依赖。使用 Codex 时优先使用随当前版本安装的系统技能。

## 第三方来源

第三方技能沿用各自的上游许可，许可证随对应目录保存。

- Find Skills，Vercel，MIT。[上游源码](https://github.com/vercel-labs/skills/tree/57217cf86ba38148a57af9e90d14a4c049558330/skills/find-skills)
- Life Decision Guide，eternity4719，MIT。[上游源码](https://github.com/eternity4719/HowToLiveBetter/tree/a481e6bcd7a1e67bbbd969c69b225286f08ff891/skills/life-decision-guide)
- Playwright Best Practices，Currents，MIT。[上游源码](https://github.com/currents-dev/playwright-best-practices-skill/tree/0b75b5835a87de1fdd202ba965f3bc5a27738fdf/playwright-best-practices)
- Pptx，Anthropic，Apache 2.0。[上游源码](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/pptx)
- Web Design Guidelines，Vercel，MIT。[上游源码](https://github.com/vercel-labs/agent-skills/tree/ba46938889d4e58635362fb8f618e1178ac3ec46/skills/web-design-guidelines) · [许可声明](https://github.com/vercel-labs/agent-skills/blob/ba46938889d4e58635362fb8f618e1178ac3ec46/README.md#license)
