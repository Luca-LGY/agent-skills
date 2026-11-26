# 域名、证书与 CDN

## DNS 与现网记录

区分注册商保存的 NS、父区的公开委派、权威服务器的回答、递归缓存和实际客户端 DNS。对比 A、AAAA、CNAME 和相关 TTL。只有 IPv4 可用时排查旧 AAAA；出现 SERVFAIL 时检查 DNSSEC、旧 DS 和签名状态。上线后少数网络仍看到旧结果时，按记录与缓存证据等待或重新测试，避免重复提交同一变更。DNS 迁移涉及既有站点时保留现有 MX、TXT、CAA 等记录，按实际需要备份并对比。[Cloudflare 完整 DNS 设置](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/) · [DNSSEC](https://developers.cloudflare.com/dns/dnssec/)

~~~bash
zone=example.com
host=ws.example.com
dig +trace "$zone" NS
dig "$zone" DS
dig "$zone" NS +short
dig "$host" A
dig "$host" AAAA
dig "$host" CNAME
~~~

随后对已核对的权威服务器用 `dig @<AUTHORITATIVE_NS> "$host" A +norecurse` 发查询，在真实公共解析路径和实际客户端上复测。使用代理或 fake-IP 时本机返回值可能与公网不同。Cloudflare `DNS only` 记录的公网回答一般为源站地址，`Proxied` 返回边缘地址，可在私下与官方网段比对；其他灰色云朵记录仍可能公开同一源站。[Cloudflare DNS 代理状态](https://developers.cloudflare.com/dns/proxy-status/) · [Cloudflare IP 段](https://www.cloudflare.com/ips/)

## TLS 与现有续期任务

分开检查已签发证书、定时任务配置和现场连接实际收到的证书。直连核对 TLS 的 SNI、证书主体、有效期、链与系统时钟。经 CDN 时客户端到边缘和边缘到源站各有一次 TLS，分别验证。原始 OpenSSL 文本、证书的私有主机名及路径应按现场要求脱敏，私钥只在授权主机的受控存储读取。

~~~bash
host=ws.example.com
port=8443
openssl s_client -connect "$host:$port" -servername "$host" \
  -verify_hostname "$host" -verify_return_error </dev/null
systemctl list-timers --all --no-pager
sudo certbot certificates
sudo ss -H -lnt '( sport = :80 )'
~~~

若证书实际由 Certbot 管理，确认是 systemd 定时器、cron、snap 还是容器定时任务。若为 `certbot.timer`，核对 `systemctl is-enabled certbot.timer`、`systemctl is-active certbot.timer` 和对应 service 日志。使用现场 `--cert-name` 识别 lineage，名称可能和域名不同。检查证书路径和运行身份能否读取现有密钥，按最小权限保留专属服务组或受控副本。

1. 查看对应 `renewal/*.conf`、`renewal-hooks/`、命令行参数和插件。dry-run 可能执行 pre/post hook，并且 webserver 插件可能触发 reload。核对 hook 内容和真实影响后，在授权范围安排演练。`--run-deploy-hooks` 另有影响，演练用的是当前有效证书。严格零重启时，若 hook 或插件会停止、启动或重启现有服务，先确认可用的挑战/部署替代方案；否则记录剩余限制。
2. HTTP-01 需要公网 TCP 80。standalone 需要空闲端口，只有验证期间监听。若原网站占用 80，先记录网站实际 HTTPS 首页或业务入口的响应、证书、进程 PID 和启动时间。核对已有 Webroot 是否实际提供挑战，再使用该 Webroot 或 DNS-01。选择能保持原站在线的验证方式，操作后按相同入口回归网站和原节点。橙云代理时核对 ACME 路径实际到达、HTTPS 重定向和 CDN WAF。DNS-01 自动续期使用按域限制的凭据，留在受控文件中；核对 DNS 传播和未来的令牌轮换。
3. 演练和正式续期后分别验证。核对新证书文件、部署后的 SNI 与证书链、服务 PID、启动时间和旧客户端。如果核心按文件间隔重读证书，确认该版本及配置的支持条件，等待实际新证书可见。Xray 某些版本的自动证书重读与 `oneTimeLoading` 有关，以安装版本的源码和实测为准。需要 reload 时先确认该操作的影响和授权。模拟续期成功只覆盖当前挑战与基本续期链路。

~~~bash
cert_name=ws.example.com
sudo certbot renew --cert-name "$cert_name" --dry-run
~~~

上例仅用于已审核插件与 hooks 后的演练。需要保存变更后的验证器、Webroot 或续期选项时，用支持的版本执行 `certbot reconfigure --cert-name "$cert_name"` 并传入经检查的目标选项。它先通过 ACME staging 验证，再保存成功的设置；同时核对该命令触发的 hooks。旧版本按该版本官方文档和维护窗口实施。持久化后按保存的配置复测定时任务及无补充参数的续期演练。记录结果、下一次续期安排及现场证书状态。[Let’s Encrypt 挑战](https://letsencrypt.org/docs/challenge-types/) · [Certbot 续期和 hooks](https://eff-certbot.readthedocs.io/en/stable/using.html#renewing-certificates) · [Certbot 修改续期配置](https://eff-certbot.readthedocs.io/en/stable/using.html#modifying-the-renewal-configuration-of-existing-certificates) · [Xray 证书重读示例](https://github.com/XTLS/Xray-core/blob/v26.10.21/transport/internet/tls/config.go#L97-L129)

## Cloudflare 与 WebSocket

先用日志和监听判断当前源站健康。把客户端边缘入口端口、Origin Rule 回源端口、源站监听的地址与协议分别列出。边缘 HTTPS 443 不要求回源同为 443，例如一个已配置的备用子域名可经 Origin Rule 回源 TCP 2053。核查规则真的是该域名、期望的 scheme 和 scope，避免全区设置连带其他站点。严格模式需验证实际回源 SNI 和来源证书的匹配、有效日期与链。Host/SNI 覆写以及其他规则能力以当前方案为准。未授权情况下只读取现有规则和测试回源。[Cloudflare 支持端口](https://developers.cloudflare.com/fundamentals/reference/network-ports/) · [Origin Rule 端口](https://developers.cloudflare.com/rules/origin-rules/examples/change-port/) · [分域 SSL 配置](https://developers.cloudflare.com/rules/configuration-rules/settings/#ssl) · [Full (strict)](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)

| 观测 | 优先查证 |
| --- | --- |
| DNS 返回旧地址、NXDOMAIN 或 SERVFAIL | 公网委派、权威回答、缓存、A/AAAA、DNSSEC，区分代理 fake-IP。 |
| 外网 TCP 超时或 Cloudflare 521/522 | 当前源站服务、两层防火墙、可达地址族、Origin Rule 与回源端口。 |
| Cloudflare 525/526 | 回源 TLS/SNI、源站完整链和有效期、证书与监听端口的对应。 |
| 边缘 HTTP 403 或 4xx | 使用实际 SNI、Host 与 WS 路径，查看对应请求的 CF-Ray 和安全事件。规则、WAF、机器人防护和源站拒绝均有可能。 |
| HTTP 404 | 以实际 WebSocket Upgrade 验证 Host/路径、反代位置和入站，不把普通网页请求当作握手。 |
| HTTP 101 且有 CF-Ray，但客户端失败 | 边缘已参与升级。继续排查 VMess 的 UUID、加密、客户端和时钟、出站连通性与应用规则。 |

仅在私有终端输入实际 WS 路径，不在日志或报告中留路径。HTTP 101 成功后连接会保持打开，curl 达到截止时间仍可从已收到的头判断 Upgrade。下例关闭应用层代理，系统 VPN/TUN 仍可影响路径。需要对照时，在相同 SNI、Host、协议和目标端口均适用的前提下，测试命令可临时使用 `--resolve` 指向一个已验证的对端地址。分别记录客户端和源站的结果。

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

对已有直连和 CDN 备用按现场回归。Cloudflare 标准 HTTP(S) 代理的成功只适用于该 WebSocket 等 HTTP 路线；Hysteria2 UDP 和 VLESS + REALITY TCP 分别用其现有客户端验证。定点回退时先确认影响范围及续期通路。下一步以[客户端真实访问](client-and-routing.md)验收。[Cloudflare WebSockets](https://developers.cloudflare.com/network/websockets/) · [Cf-Ray](https://developers.cloudflare.com/fundamentals/reference/http-headers/#cf-ray) · [Cloudflare 5xx](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)
