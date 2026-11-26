# 客户端、路径与性能

## 用真实客户端逐条复测

记录当前节点、协议、端口、测试设备、网络和时间。优先对正在失败的应用与网络复现，同时选一条有效线路做对照。用同一客户端版本和正常证书校验，分别检查实际流量是否命中当前节点，以及浏览器或实际应用能否持续工作。TCP 通、代理延迟显示、WebSocket 的 101 都只提供局部证据。证书正常、握手升级、鉴权、服务端出站与浏览器播放分别记录。

在 Clash Verge Rev 中核对当前订阅实际启用，检查「代理 → 规则」内的策略组和节点。需要重新导入已有私有文件时用「订阅 → 新建 → 本地」，macOS 文件选择器可按 Shift + Command + G 转到配置目录。保留先前能用的文件。客户端配置与导入后的副本都可能含认证材料，本地文件限制为 0600。浏览器随系统走代理时核对「系统代理」；只测节点也可让 curl 指定 Mihomo 的本地 SOCKS，避开改变全局设置。移动客户端检查自己的所选配置、隧道状态与应用流量策略。[Clash Verge Rev 本地导入](https://www.clashverge.dev/guide/profile.html#本地配置) · [Clash Verge Rev 快速入门](https://www.clashverge.dev/guide/quickstart.html)

下例把端口替换为当前本地混合或 SOCKS 端口。`socks5h` 把目标域名交给代理处理。探测后在 Mihomo 的连接记录检查实际策略链，防止规则命中 DIRECT 或其他线路；有需要时在私下核对 VPS 预期出口。站点有流媒体时测试真实播放、拖动和稳定性。修改客户端文件且需保护现用代理时，可用独立临时目录、环回端口和该版本的 `mihomo -t -d <DIR> -f <FILE>` 验证语法后启动；结束只关闭自己启动的进程。保留可识别的副本，用相同配置做最终实测。[Mihomo 混合端口](https://wiki.metacubex.one/en/config/inbound/port/) · [Mihomo API](https://wiki.metacubex.one/en/api/) · [curl 代理选项](https://curl.se/docs/manpage.html#--proxy)

~~~bash
mixed_port=7897
curl -q --noproxy '' --proxy "socks5h://127.0.0.1:$mixed_port" \
  --connect-timeout 8 --max-time 20 --fail --silent --show-error \
  --output /dev/null \
  --write-out 'HTTP %{http_code}, TTFB %{time_starttransfer}s, total %{time_total}s\n' \
  'https://example.com/'
~~~

命令示例测普通 HTTPS，不代表所有网站。VLESS + REALITY 失败时核对协议核心版本、时间、SNI、当前 TLS 目标、UUID、公钥、Short ID 和 flow。Hysteria2 失败时检查 UDP、两层防火墙、客户端 SNI、证书指纹或公信链、密码，再做 UDP 客户端实测。已配置的 AnyTLS 可检查 sing-box 实例实际读取的配置文件、TLS 和监听，并用兼容的客户端复测。VMess + WebSocket + TLS 按当前配置核对入口地址、端口、SNI、Host、路径和 UUID。更换拨号对端进行诊断仍保留正常 SNI/Host 和证书验证，并按交付配置用正常 DNS 复测。[Mihomo VLESS](https://wiki.metacubex.one/en/config/proxies/vless/) · [Mihomo Hysteria2](https://wiki.metacubex.one/en/config/proxies/hysteria2/) · [Mihomo VMess](https://wiki.metacubex.one/en/config/proxies/vmess/)

## 对照 Mac、移动端和实际网络

macOS 的应用代理、系统 TUN、VPN 和上游路由可能叠加。`curl --noproxy '*'` 仅绕过应用层代理。对目标用 `route -n get <TARGET>` 只看实际接口，`utun` 表示该测试可能走隧道。需要源站和 CDN 的物理线路对照时，先识别能联网的实际网卡并验证 scoped route，再将诊断 IPv4 套接字绑定 `IP_BOUND_IF`，例如在 Darwin 中连接前调用 `sock.setsockopt(socket.IPPROTO_IP, 25, socket.if_nametoindex(iface))`。也可以在独立 Mihomo 进程指定 `interface-name`。保持原系统路由、DNS 和当前 VPN 设置。系统强制的 VPN 或上游路由器仍可能影响特定路径，附上测试范围。客户端 DNS、IPv4/IPv6、TUN 分流、无线网与蜂窝网都分别辨认。[Apple VPN 路由](https://developer.apple.com/documentation/networkextension/routing-your-vpn-network-traffic) · [Apple IP_BOUND_IF 源码](https://github.com/apple/darwin-xnu/blob/main/bsd/netinet/in.h) · [Mihomo 出站接口](https://wiki.metacubex.one/en/config/general/#outbound-interface)

移动端失败时先记录所在网络、应用、错误码、协议和端口。在用户实际失败的网络比较 CDN、UDP 直连和 TCP 直连的握手及实际访问，再用获准的独立网络作对照。Mac 的成功只说明 Mac 上当次网络可用。若只具备 Mac 或服务器的证据，说明移动端覆盖范围；可以先验证剩余层，再拿到实际故障网络结果判断是否恢复。某线路直连超时而同网络 CDN 可用，说明该网络有可行备用，归因仍需同条件测试。

## 优先级、300 ms 与优选 IP

- 按用户实际用途排序。先考虑哪条线路在目标网络稳定完成多个实际 HTTPS 请求和应用任务，再比较延迟、尾部延迟、吞吐、丢包和恢复。CDN 可作为该网络实测稳定时的首选或直连失败时的备用；CDN 波动而 Hysteria2 已验证时可用 UDP，UDP 不可用再评估现有 TCP 直连。把策略变化限定在用户授权的配置，测试前保留当前设置。
- 延迟显示高于 300 ms 时先确定数值含义，TCP 建连、TLS、HTTPing 热连接、客户端探测 URL 和页面 TTFB 都有不同基线。记录同一路由、目标、测试方式和样本数，比较一组重复测试及实际播放。若 300 ms 是用户明确提出的目标，按双方约定的测量方式和网络验收，并说明实际达不到的环节。单次结果只反映该时段。
- 仅在确有链路波动或用户需要时测试优选 IP。使用相关 CDN 的公开合法测试地址和少量官方网段候选，核对源头、版本和发布包完整性。用实际受影响网络、正确端口、小并发和临时测试文件，分别验证候选的名称解析、正常证书校验、真实 CDN Host/SNI、WS Upgrade 和原配置客户端的 HTTPS/出口。独立测试站上测速成功的边缘地址，仍可能对用户域名返回 403。保留经正常 DNS 验证的配置作为回退；测速结论也会随 Anycast、地区和时段变化。

[XIU2/CloudflareSpeedTest](https://github.com/XIU2/CloudflareSpeedTest) · [Cloudflare IP 段](https://www.cloudflare.com/ips/) · [Cloudflare 回源验证](dns-tls-and-cdn.md#cloudflare-与-websocket)

运行 CFST 时区分延迟和吞吐，`-dd` 的 0.00 MB/s 列表示这轮没有下载测试。默认项目测试 URL 不保证可用；若启用下载仍显示 0.00，先看实际 HTTP 状态、重定向及代理/TUN，再对比 Cloudflare 自有的限量示例端点。两种不同网站的结果不能直接推断自有服务性能。下例以少量获准的公开 CDN 地址文件测试工具，只在临时目录运行，端点与上限按测试目标核对。短时小样本可验证测速功能，吞吐定量需在目标网络、可比端点和协议上充分采样。[CFST 下载测试说明](https://github.com/XIU2/CloudflareSpeedTest/discussions/490) · [Cloudflare 测速站](https://speed.cloudflare.com/)

~~~bash
./cfst -f public-candidates.txt -n 2 -t 2 -dn 1 -dt 2 -tp 443 -o "" \
  -url 'https://speed.cloudflare.com/__down?bytes=2000000'
~~~

现有配置可以在本地做比较或生成候选配置。需要转换时优先私有本地处理，额外的 Worker、KV 和订阅发布需按单独授权处理其中的认证数据。暂停优选工作时，用正常解析交付已实测可用的路线。

## IP 归属与信誉

分别核对源站地址和真实代理出口的网络归属、前缀、ASN、地理数据和地址族。对比运营商发布的 geofeed、RIR 登记和目标应用实际识别的地区。信誉结果看具体名单、时间和分类；垃圾邮件策略名单与网页访问表现是不同的指标。仅在授权范围向测试服务提供必要数据，优先私下使用供应商和权威数据源，公开报告省去地址、账户或凭据。[IANA RDAP 登记](https://www.iana.org/assignments/rdap-ipv4/rdap-ipv4.xhtml) · [IETF geofeed](https://www.rfc-editor.org/rfc/rfc9632.html) · [Spamhaus PBL](https://www.spamhaus.org/blocklists/policy-blocklist/)
