---
name: vps-vpn-setup
description: Use when a new or replacement user-owned VPS needs VPN or proxy nodes built like the previous 3x-ui deployment, across any provider. 新 VPS、换机复建、VLESS REALITY、Hysteria2、域名 VMess 与 Cloudflare CDN。
---

# Vps-搭建

接手用户拥有的新 VPS，按上次验证过的方案搭到客户端可用。沿用的是部署架构、检查和验收方法；主机商、账号、注册商、端口和凭据从这次实况确定。用户明确指定另一种 VPN 协议或只要其中一项时，按本次要求。现有 VPS 的巡检、升级、续期和故障处理使用 `$vps-ops`。

## 完整复建的默认拓扑

用户说“像上次一样”“按相同的方法搭”且未缩小范围时，按以下拓扑执行。端口先查现场，冲突时报告影响并选独立端口。

| 组件 | 默认例子 |
| --- | --- |
| 3x-ui 管理 | 环回 TCP 54321，由本机 SSH 转发，保持 SSH 原端口 |
| VLESS + REALITY | 直连 TCP 443 |
| Hysteria2 | 直连 UDP 8443 |
| 直连域名节点 | 灰云 VMess + WebSocket + TLS，TCP 8443 |
| CDN 备用节点 | 橙云独立 VMess + WebSocket + TLS，Cloudflare 边缘 TCP 443 → VPS TCP 2053 |
| HTTP-01 | 签发和续期期间用 TCP 80，故障或冲突时按现有环境选可用挑战 |
| AnyTLS | 当前面板缺少支持时提供独立 sing-box 方案；用户要求上线时执行该项 |

## 执行与验收

1. **核对主机和范围。** 用获授权的服务资料、SSH 或账号定位新 VPS，核对 OS、架构、资源、现有进程和监听、SSH 主机密钥、两层防火墙以及域名控制权。记录基线 IP 归属和实际网络可用性。端口有冲突或可能影响已有服务时，先说明受影响的服务和方案。采购或查订单仅在用户本次要求时处理。使用 RackNerd 或核对历史视频时，再看下方专项参考。
2. **备份并部署。** 保存涉及资源的初始配置或快照，记录可回退节点。新增 3x-ui 在已有部署上先复用、空机用官方稳定版。在现有服务旁增量部署时，先独立验证配置、端口和证书，再选已验证的加载路径。用户要求旧进程零重启时，若面板可能自动排队重启，就在授权范围内使用独立持久实例；原面板管理和零重启无法同时满足时指出决策依赖。面板本身通过本机隧道验收。
3. **接入域名与 CDN。** 已有合适的 DNS 区或 Cloudflare 区时优先复用。确需委派时先盘点现有 DNS 和 DNSSEC，再在已授权的注册商及 Cloudflare 操作。用户已提供域名及必要访问时，把灰云直连和橙云备用都做完，使用独立 Host、路径、UUID 和证书，保留旧记录。缺少域名、DNS 或授权时，完成可交付的直连部分并准确写明阻塞。购买、资料提交和无关域名迁移按实际任务处理。
4. **验证到客户端。** 逐条验证监听、公共 DNS、证书和 WebSocket 回源（涉及的线路），再用真实客户端 HTTPS 和私下的出口核对验收。对现有线路回归，检查面板和旧进程的 PID、启动时间及入站配置。Cron 或 Certbot 定时器、模拟续期与线上实际提供的证书各自验证。若只能覆盖当前网络，写清该范围。
5. **交付能使用的结果。** 生成私有的 Clash 兼容配置文件，权限 `0600`，另存以保留现有配置。沿用上次默认时，将已实测的 CDN 排在前面，保留 VLESS、Hysteria2 和域名直连可切换。提供 Clash Verge 和手机 FlClash 的导入、选节点和复测步骤。报告安装命令、版本、各段端口、认证和证书校验方式、备份位置、更新与回退入口。已测试可用、已配置但未实测、未配置及阻塞项分别写清楚。交付面板入口；如上次一样需要登录 Mac 后即可打开面板，沿用或按授权配置可非交互启动的本机 SSH 隧道。

账号、密码、真实 IP、UUID、私钥、订阅地址、节点链接和二维码只留在受控的实际配置及操作渠道，技能资料和公开记录用占位符或脱敏结果。用户若只要求检查，交付只读结论。优选 IP、第三方订阅转换或更换客户端现用配置时按用户实际需求另外判断。

## 按需读取

- [主机、面板与入站](references/host-and-inbounds.md) · 供应商中立的检查、安装、隧道、VLESS、Hysteria2、备份、热加载
- [DNS、证书与 CDN](references/domain-and-cdn.md) · 注册商委派、灰云 VMess、橙云备用、证书和回退
- [配置文件、IP 检查与验收](references/client-delivery.md) · 基线检测、客户端文件、本机与手机、实际 HTTPS 和网络范围
- [AnyTLS 独立方案](references/anytls.md) · sing-box 预案和部署条件
- [RackNerd 专项和历史教程](references/racknerd-and-tutorials.md) · 仅在使用该供应商或核对上次教程时读取
