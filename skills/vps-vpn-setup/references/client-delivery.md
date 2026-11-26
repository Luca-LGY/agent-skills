# IP 检查、客户端交付与网络验收

## 导入并选用节点

生成用户侧可识别的私有配置名，例如 `VPS-Nodes.yaml`。以下 RackNerd 文件名和组名是之前使用过的例子，其他 VPS 采用本次输出的文件和组名。配置文件含节点认证材料，把它保存在当前用户可读写的本地目录，权限设为 `0600`。Clash Verge Rev 导入时会在自己的 profiles 目录留一份副本，也应按私有配置处理。公开教程、工单和截图只记录协议、端口、测试结果和时间，省去实际域名、源站和出口地址、账号、令牌、UUID、私钥、节点链接和二维码。[Clash Verge Rev 本地导入](https://www.clashverge.dev/guide/profile.html#本地配置)

1. 在 Clash Verge Rev 打开「订阅 → 新建」，类型选「本地」。选择文件时在 macOS 按 Shift + Command + G，前往本次交付的文件目录并选择 YAML。
2. 保存并点击新配置使其生效。进入「代理」，切到「规则」，打开本次生成的策略组并选择要测的节点。要测使用系统代理的浏览器时，打开「系统代理」；也可以保留测试前的系统设置，用下文的 SOCKS 命令显式指定本地代理。
3. 使用手机 FlClash 时，把私有 YAML 通过受控渠道放到设备，在配置界面用本地文件导入并启用。选定对应策略组与节点，允许本机 VPN 连接后，用手机流量或 Wi-Fi 测实际应用。不同版本的界面以现场为准。示例节点名和策略组中的顺序见下表。用其他 VPS 或客户端配置时，以当前文件和界面显示为准。保留先前可用订阅，出现问题时可以切回原节点或原配置。[Clash Verge Rev 快速入门](https://www.clashverge.dev/guide/quickstart.html) · [FlClash](https://github.com/chen08209/FlClash)

| 顺序 | 示例界面节点名 | 连接方式 |
| --- | --- | --- |
| 1 | RackNerd Cloudflare CDN | VMess + WebSocket + TLS，Cloudflare HTTPS 代理 |
| 2 | RackNerd Private | VLESS + REALITY，TCP 直连 |
| 3 | RackNerd Hysteria2 | Hysteria2，UDP 直连 |
| 4 | RackNerd-Domain-WS | VMess + WebSocket + TLS，域名直连 |

维护 VMess 配置时，`server` 是该节点的入口，`port` 是入口端口，`uuid` 对应服务端用户 ID，`network` 设为 `ws`，`tls` 设为 `true`。`servername` 对应 TLS 的 SNI，`ws-opts.headers.Host` 对应 WebSocket 的 HTTP Host，`ws-opts.path` 应与服务端一致。CDN 节点的入口域名、SNI 和 Host 通常指同一个已代理的子域名。保持正常证书校验。直连节点、CDN 节点和相应 TLS 证书按各自的配置核对。[Mihomo VMess](https://wiki.metacubex.one/en/config/proxies/vmess/) · [WebSocket 传输字段](https://wiki.metacubex.one/en/config/proxies/transport/#ws-opts)

## 按层验证

| 检查点 | 看什么 | 结果怎么用 |
| --- | --- | --- |
| 服务端 | 面板和 Xray 是否运行，监听的地址、TCP/UDP 与端口，服务日志和系统、供应商防火墙 | 在 VPS 本地验证对应入口。源站本身超时、拒绝或证书失败时，先定位监听或证书。 |
| DNS | 父区委派、权威记录、公共和实际客户端解析，分别检查 A 与 AAAA | 源站直连记录应指向预期入口。CDN 记录应返回 Cloudflare 的边缘地址。其他直连记录仍可能公开同一源站。 |
| TLS | 按域名验证 SNI、证书有效期、证书链、系统时钟 | CDN 有客户端到边缘及边缘到源站两段 TLS。分别核对，不用关闭证书验证。 |
| WebSocket | 用 HTTP/1.1 正确发出 Upgrade 请求，使用当前 Host 和路径，检查 CDN 侧 101 Switching Protocols 与 CF-Ray | 这一组合说明经 Cloudflare 完成了 WebSocket 升级。CF-Ray 也可见于边缘错误响应。只访问普通网页路径可能返回 404，不能替代 Upgrade 测试。 |
| 实际代理 | 用 Mihomo 选定该节点，经本地 SOCKS 发起新的 HTTPS 请求，核对连接使用的策略链 | 只有实际业务请求才能覆盖节点鉴权、协议收发与服务器出站。需要核实出口时，私下比对 VPS 的已知出口与可信测试端点的结果。 |
| 浏览器 | 打开用户实际要用的站点，验证浏览器连接命中所选节点。视频可播放一段并尝试拖动进度 | 观察是否持续加载、何时报错、是否只在某个清晰度或网络复现。网页能打开或测速有延迟值，仍有必要验证播放链路。 |

修改前记录现有节点的结果。修改后沿同样路径逐条复测，包含所有原有节点和新增节点。按[主流程](../SKILL.md)核对面板和代理核心的 PID 及启动时间、原监听、原入站配置和备份。进程仍在只能说明进程在线，需用客户端复测原线路的业务访问。[Cloudflare WebSocket](https://developers.cloudflare.com/network/websockets/) · [Cloudflare IP 段](https://www.cloudflare.com/ips/) · [CF-Ray](https://developers.cloudflare.com/fundamentals/reference/http-headers/#cf-ray) · [Cloudflare 回源错误](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)

以下命令只发起一次普通 HTTPS 请求并输出状态和用时。把混合端口改成 Clash Verge Rev 当前所显示的本地端口。socks5h 将目标主机名交给本地 Mihomo 处理。请求后在「连接」里检查策略链是否包含刚选的节点，避免规则把探测站点分流到直连或其他节点。[curl 代理选项](https://curl.se/docs/manpage.html#--proxy) · [Mihomo 混合端口](https://wiki.metacubex.one/en/config/inbound/port/) · [Mihomo 连接 API](https://wiki.metacubex.one/en/api/)

~~~bash
MIXED_PORT=7897
curl -q --noproxy '' --proxy "socks5h://127.0.0.1:$MIXED_PORT" \
  --connect-timeout 8 --max-time 20 --fail --silent --show-error \
  --output /dev/null --write-out 'HTTP %{http_code}, total %{time_total}s\n' \
  'https://example.com/'
~~~

单独验证 CDN 回源时，在私有终端输入实际 WebSocket 路径，保持 TLS 校验，观察 HTTP 响应头。以下以示例域名说明，不保存请求路径。WebSocket 返回 101 后会保持连接，curl 到达时间上限而退出时仍以已收到的升级响应为准。

~~~bash
cdn_host=cdn.example.com
printf 'WebSocket path: ' >&2
IFS= read -r -s ws_path
printf '\n' >&2
curl -q --noproxy '*' --http1.1 --silent --max-time 8 \
  -H 'Connection: Upgrade' -H 'Upgrade: websocket' \
  -H 'Sec-WebSocket-Version: 13' \
  -H "Sec-WebSocket-Key: $(openssl rand -base64 16)" \
  --dump-header - --output /dev/null "https://$cdn_host$ws_path" |
  awk 'tolower($0) ~ /^http\/|^cf-ray:/'
unset ws_path
~~~

隔离复测时给 Mihomo 一份临时配置目录，先执行 `mihomo -t -d <DIR> -f <FILE>`，再用独立的环回混合端口启动。逐条选定节点，以显式 SOCKS 和实际 HTTPS 记录结果，必要时用可信出口检测响应和有授权的 VPS 出口作私下比对。只停止临时进程。发布的新配置可再跑一次语法检查并确认与实测文件一致。

命令通过而浏览器失败时，检查浏览器是否遵循系统代理，连接记录是否命中预期节点，以及两个应用是否用了不同的 DNS。复测时新建连接，避免沿用上一个节点已建立的会话。可在 YouTube 播放器中查看 Stats for nerds，私下记录缓冲、丢帧或连接速度。测试结果写文字即可。[YouTube 播放诊断](https://support.google.com/youtube/answer/7519898)

## 现有代理环境下的网络归因

普通请求即使跳过 HTTP/SOCKS 代理设置，也可能走已有 VPN、TUN、按应用的网络策略或上游路由器代理。macOS 可用 route -n get 对单一目标做只读查询，保留 interface 字段。utun 表示普通路由可能走隧道。在有多个网卡时先辨认可用的物理接口。要做有范围的对照，诊断用套接字先设置 Darwin 的 IP_BOUND_IF，或让独立 Mihomo 进程设定 interface-name，使用本机回环监听和单独的临时配置。支持条件受系统 VPN 和上游网络路由影响，保留该限制，并避免更改系统路由或停用用户正在使用的代理。[Apple VPN 路由](https://developer.apple.com/documentation/networkextension/routing-your-vpn-network-traffic?changes=l__4) · [Apple XNU 的 IP_BOUND_IF](https://github.com/apple/darwin-xnu/blob/main/bsd/netinet/in.h) · [Mihomo 出站接口](https://wiki.metacubex.one/en/config/general/#outbound-interface) · [Mihomo Darwin 实现](https://github.com/MetaCubeX/mihomo/blob/Alpha/component/dialer/bind_darwin.go)

在同一个受影响网络分别测原直连与 CDN，并记录两者不同的主机、端口或协议。若要隔离单一变量，只在同一服务确实接受两种连接时，才保持相同 SNI、Host、路径或端口并切换对端。解析和拨号分开判断时，可以在临时测试中指定一个对端地址，再用交付配置按域名解析复测。记录网络类型、时间、使用的接口、IPv4/IPv6 与超时阶段。另一个独立网络可用于排除单一 ISP 或本地网络问题。如只能在已有代理的 Mac 或 VPS 上测试，明确记录测试的覆盖范围。受影响网络直连超时而 CDN 连接成功，可作为该线路的可用性证据，单靠这组结果无法确定中断发生在哪个网络环节。

## IP 质量与信誉

历史参考为 [Deepchiil 的 X 帖](https://x.com/Deepchiil/status/2124484638622314881)。此次公开读取返回 403，搜索也没有找到可核对的正文。以下是通用检查方法，引用该帖的具体结论前先取得原文。

| 检查项 | 记录什么 |
| --- | --- |
| 归属与地理数据 | 源站地址和实际代理出口分别核对。查 IP 前缀、ASN、网络运营者及区域，记录数据源和日期。RDAP 登记地址、运营者发布的 geofeed 和应用识别的地区可能不同。 |
| 出口类型 | 记录第三方对机房、住宅、可匿名代理或共享出口的分类。显著影响使用时用多源交叉核对，并分别测试 IPv4/IPv6。 |
| 滥用与信誉 | 记录命中的具体名单、类别和更新时间。区分邮件发送政策与已知滥用记录。例如 Spamhaus PBL 表示地址不应直连投递邮件，不能由此判断该 IP 的网页访问或安全性。 |
| 线路与稳定性 | 同一网络、同一时段对照连通性、延迟、抖动、丢包和重复握手结果。按实际用途分别测 UDP/TCP，并用用户实际访问的网站验证。 |
| 站点表现 | 记录目标网站、登录或播放器的真实行为，如加载失败、需要验证、区域限制及可复现条件。将单个站点的现象和其它站点的访问结果分别记录。 |

先用自有 VPS、客户端及供应商控制台的私有数据核对。第三方站点通常能收到查询者的来源地址，也可能记录被查询的源站地址。仅在符合授权和隐私要求时发送必要的公开信息，优先选信誉数据的原始来源；不向公开探针提交未公开的源站地址、私有节点路径或认证资料。报告只列测试日期、来源、类型、结果，以及必要的脱敏范围。[IANA RDAP 服务登记](https://www.iana.org/assignments/rdap-ipv4/rdap-ipv4.xhtml) · [IETF geofeed](https://www.rfc-editor.org/rfc/rfc9632.html) · [Spamhaus PBL](https://www.spamhaus.org/blocklists/policy-blocklist/)

## 临时切换与后续复测

CDN 线路不可用时，在同一配置切换到已验证的直连 Hysteria2、VLESS + REALITY 或域名 VMess，再检查实际访问。Hysteria2 走 UDP，VLESS + REALITY 和域名 VMess 的示例走 TCP，适合分别确认两种传输的可达性。普通 Cloudflare HTTP/HTTPS 代理的 WebSocket 测试不能用于判断 UDP 线路。设备、Wi-Fi 或运营商变化后，在实际失败的网络上复测。可用用户选定的独立网络做对照。若长期需要另一个协议，在确认客户端支持和端口条件后评估独立 AnyTLS 方案。[Cloudflare 支持的端口](https://developers.cloudflare.com/fundamentals/reference/network-ports/) · [Mihomo Hysteria2](https://wiki.metacubex.one/en/config/proxies/hysteria2/) · [sing-box AnyTLS](https://sing-box.sagernet.org/configuration/inbound/anytls/)
