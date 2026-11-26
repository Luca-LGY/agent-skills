# RackNerd 专项与复建教程来源

这份参考用于核对上次教程，或本次明确使用 RackNerd、NameSilo 的环节。其他供应商沿用自身的控制台、账号和网络设置，不套用 RackNerd 的订单活动和语言页面。

## 账户入口和语言

| 入口 | 用途 | 核对 |
| --- | --- | --- |
| [RackNerd 客户中心](https://my.racknerd.com/clientarea.php) | 账单、订单、服务和工单 | 核对账户、商品和对应服务 |
| [RackNerd ctrl](https://www.racknerd.com/ctrl-control-panel) | VPS 控制台、系统、电源、月流量和供应商网络防火墙 | 按客户中心对应服务进入，核对 VPS 名称与状态 |
| [3x-ui](https://github.com/MHSanaei/3x-ui) | 自行部署的 Xray 面板，管理入站、客户端和订阅 | 从已授权的管理入口访问，核对版本及访问方式 |

- 从供应商官方入口使用获授权的账户或现有会话。遇到登录、双因素认证或人机校验时，依照当前工具的确认要求处理。账户凭据、验证码和恢复码只用于对应的授权流程。
- 改客户中心语言时，先找当前页面提供的语言选择器。用户只说「中文」时优先中文简体，页面只提供繁体时可采用繁体并在结果里说明。重新打开客户中心，确认导航和账单页面已使用所选语言。
- ctrl 和 3x-ui 的语言设置各自核对。ctrl 的网络防火墙与 VPS 系统防火墙分别检查。ctrl 的重装和 One-Click Apps 操作会清除 VPS 数据，日常面板维护从系统内进行。[RackNerd ctrl 发布说明](https://blog.racknerd.com/racknerd-launches-ctrl-a-proprietary-platform-built-for-the-ai-era/)

## 核验黑五月流量加倍

1. 通过获授权的客户中心或邮箱，找原始订单确认。用产品、下单日期及对应服务交叉核对。优先取确认邮件或订单详情标为 `Order Number` 的值。发票标识 `Invoice #`、服务标识 `Service ID` 以及支付流水分别对应其他记录。订单号常见为十位，实际以供应商字段为准。
2. 查当期 RackNerd 销售页及供应商在论坛发布的原帖。核对年份、计划、服务开通状态，以及当前仍适用的申请渠道、时限和规则。促销页长期复用同一个 URL，每次均核对实际年份。[RackNerd 黑五销售页](https://www.racknerd.com/BlackFriday/)
3. 查看 ctrl 中当前月流量总额度及已有工单或回复。先确认是否已有待处理或已通过的同一订单申请。多笔订单分别核对资格，只有活动允许时才合并请求。
4. 准备最简申请内容。只有在用户明确同意将指定订单号发到指定公开活动帖时，才发布含订单号的回复。活动允许走支持工单时，可使用获授权的私密工单。公开内容仅包含申请所需字段。

### 已核验的历史例子

RackNerd 发帖人明确说明，2026 黑五所列 KVM VPS 套餐可在该帖提交订单号申请免费加倍。该活动的年付 15.98 美元 1 GB VPS 套餐列出每月 3 TB，按该规则申请后对应 6 TB。端口速率按套餐独立核对。此例用于识别活动，未来资格、报价和提交规则需重新核实。[RackNerd 2026 黑五原帖](https://lowendtalk.com/discussion/223558/racknerd-s-black-friday-takeover-new-deals-new-tech-adminbolt-hosting-hundreds-of-giveaways)

### 英文申请草稿

```text
Hi RackNerd team, please apply the Black Friday double monthly transfer offer
to my eligible VPS order.

Order number: <用户确认的订单号>

Thank you!
```

发送前在授权环境中核对占位符。可以按实际活动补充套餐或年份。邮件地址、源站信息、机密凭据及其他账单细节留在授权的私密界面。

### 核对申请进度

- 尚未发送时说明已拟好草稿。公开帖待授权时，说明需要确认的公开字段和目的地。
- 已发出申请时记录渠道和状态，并区分供应商回复中的「已收到」与「已调整」。
- 以 ctrl 的当月**总额度**或供应商确认作为生效依据。若面板仍显示旧额度，分别记录供应商回复和面板读数，避免重复提交。私密记录中用必要的最少标识。

## 域名注册商资料和验证

- 在官方注册商页面核对账户资料与目标域名的注册联系人。使用用户本人或获授权组织提供的真实全名、地址、邮箱和电话。缺少必填资料时，由用户提供准确值或接管填写。字段示例只用通用占位符表示。[NameSilo 联系人管理](https://www.namesilo.com/support/v2/articles/domain-manager/update-domain-contacts)
- 保存前确认页面实际针对的账户、域名和联系人角色。单纯保存资料与购买域名、续费、接受新条款或注册人转让采用各自的操作确认，按当前页面和工具要求执行。
- 如需购买或续期，先核对域名拼写、期限、首年与续费金额、附加项和合计。工具要求用户接管时，停在付款或条款确认页面。
- 保存后离开并重新打开目标资料页，核对持久化后的字段和成功提示，摘要里只写状态。若出现邮箱待验证提示，按该账户收到的真实验证邮件处理，最终复查页面提示和域名状态。[NameSilo WHOIS 邮箱验证](https://www.namesilo.com/support/v2/articles/general-terms/whois-email-verification)
- 注册资料准确性、隐私代理和 DNS 委派各自核对。注册商负责 NS 记录，Cloudflare 负责其托管区内的记录。切换后用注册商页面和权威 DNS 对照结果。[NameSilo 注册条款](https://www.namesilo.com/support/v2/articles/general-terms/terms-and-conditions) · [Cloudflare 完整 DNS 接入](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)

## 用户引用的教程

| 资料 | 已核实章节或用途 |
| --- | --- |
| [无限芝士 · 从零开始搭建 VPS 节点](https://www.youtube.com/watch?v=MuWTmEiNe1g) | 4:18 登录 VPS、6:09 安装面板、8:08 搭建节点、11:57 搭建带域名的节点、15:48 使用节点、16:21 节点被墙、18:17 安全事项 |
| [无限芝士 · 域名解析与托管到 Cloudflare](https://www.youtube.com/watch?v=x_-76QVuC3c) | 2:41 域名解析、4:14 域名托管 |
| [无限芝士 · 3x-ui 面板全面升级](https://www.youtube.com/watch?v=TRVE7sVTgWw) | 0:04 安装面板、4:31 搭建节点、5:49 导入节点、7:28 问题汇总 |
| [无限芝士 · 用 Cloudflare CDN 恢复节点访问](https://www.youtube.com/watch?v=NnyG3DyZbN8) | 2:33 获取 CDN、3:30 解析域名、4:52 安装面板、6:26 搭建节点、9:22 被墙风险、10:00 加速问题 |
| [Deepchiil · 用户引用的 IP 质量检测资料](https://x.com/Deepchiil/status/2124484638622314881) | 核查时原帖返回 403。每次使用以能读取的正文、用户提供的摘录或可独立验证的命令为依据。参见 [客户端与连通性诊断](client-delivery.md)。 |

章节依据 YouTube 公开页面。沿用教程的操作目标，在已部署 VPS 上以实际版本、已有端口、现行文档和可回退的变更为准。第三方命令先审阅来源、版本和执行影响。只有取得证据才能判断线路故障的环节。

## 优先核对的官方文档

- [3x-ui 安装](https://github.com/MHSanaei/3x-ui/wiki/Installation) · [当前稳定版](https://github.com/MHSanaei/3x-ui/releases/latest)
- [3x-ui 备份与恢复](https://github.com/MHSanaei/3x-ui/blob/main/docs/content/docs/en/operations/backup-restore.mdx) · [入站 API](https://github.com/MHSanaei/3x-ui/blob/main/docs/content/docs/en/reference/api/inbounds.mdx)
- [Cloudflare DNS 代理状态](https://developers.cloudflare.com/dns/proxy-status/) · [WebSocket](https://developers.cloudflare.com/network/websockets/) · [代理端口](https://developers.cloudflare.com/fundamentals/reference/network-ports/)
- [Let’s Encrypt 验证方式](https://letsencrypt.org/docs/challenge-types/) · [Clash Verge Rev 订阅与本地配置](https://www.clashverge.dev/guide/profile.html)
