# 域名、证书与 Cloudflare CDN

## 1. 注册商与委派

确认域名归属、实际注册商、权威 DNS 和 Cloudflare 区状态。已托管到可用的 Cloudflare 区时直接检查记录和委派；仅做直连时可以保留现有 DNS 托管。需要上 Cloudflare CDN 且尚无合适托管区时，在授权范围内办理委派。注册资料和邮箱按当前注册商流程核验；操作 NameSilo 时参见 [历史注册商流程](racknerd-and-tutorials.md#域名注册商资料和验证)。

1. 在用户的 Cloudflare 账号添加域名，确认实际方案和 Cloudflare 分配的 NS。迁移现有域名时先记录 A、AAAA、CNAME、MX、TXT、CAA 等必要记录及 DNSSEC 状态，核对自动扫描结果。按原注册局的实际 DS 状态处理 DNSSEC 迁移，防止启用旧 DS 导致 `SERVFAIL`。全新域名查到无旧记录和 DS 时可直接切换。
2. 在实际注册商的 **NameServers** 处替换委派。填 Cloudflare 本次给出的权威 NS 完整集合，移除已经替换的默认项。NameSilo 若仍显示多余默认项，用对应移除控件。保存后核对注册商、Cloudflare 提示、父区与递归的实际记录。
3. 分开检查注册商（或注册局 RDAP）、顶级域的权威委派、Cloudflare 权威记录和递归解析。注册商显示保存成功后，注册局分发和解析器缓存仍有时差。用授权 VPS 或能访问真实公共 DNS 的网络交叉核对。不同解析器返回不同结果时先找正面和负面 TTL、旧 NS、DNSSEC 或代理的 DNS 拦截。收到旧委派时无需重新提交同一变更。

```bash
zone=example.com
host=ws.example.com
dig +trace "$zone" NS
dig @8.8.8.8 "$host" A +short
dig @1.0.0.1 "$host" A +short
dig @8.8.8.8 "$host" AAAA +short
```

从用户自己的 zone 页面取实际 NS，再用 `dig @<CLOUDFLARE_NS> ws.example.com A +norecurse` 核对权威响应。在公共 DNS 回到目标地址前，继续准备配置和备份，等待委派实际生效后再请求证书。向用户准确写明当前阻塞。 [NameSilo Nameserver Manager](https://www.namesilo.com/support/v2/articles/domain-manager/nameserver-manager) · [Cloudflare 完整 DNS 设置](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/) · [Cloudflare DNSSEC 迁移](https://developers.cloudflare.com/dns/dnssec/)

## 2. 灰云直连 VMess

在 Cloudflare 新建用户自有一级子域，例如 `ws.example.com`，添加指向 VPS IPv4 的 `A` 记录并选 `DNS only`。确认 IPv6 可从客户端和验证机构到达时再加 `AAAA`。IPv6-only VPS 用实际可用的 IPv6 记录并验证各客户端网络；仅支持 IPv4 的客户端不能按直连已通过交付。核对公开 A、AAAA 和授权源站一致；灰云记录会公开解析结果，记载流程时不截图或写出实际地址。

在 3x-ui 新建 VMess 入站，选择 WebSocket 和 TLS，使用新 UUID 和独立随机 WS 路径。给客户端服务器地址、SNI 与 WebSocket Host 填同一子域，路径与服务端匹配，启用证书校验。Xray 的 WS Host 校验通常精确匹配一个主机名，并忽略 Host 中的端口部分，核对当前源码。VMess 的 `alterId` 为 `0`，现代 Mihomo 客户端可用 `cipher: auto`。TCP 443 已由 VLESS 占用时，选空闲 TCP 8443；已有 UDP 8443 还需另行验证。证书给 Xray 使用 `fullchain.pem` 与 `privkey.pem`，先 dry-run 独立配置，然后热加载。 [原基础视频的域名部分](https://www.youtube.com/watch?v=MuWTmEiNe1g&t=717s) · [Xray WebSocket](https://xtls.github.io/en/config/transports/websocket.html) · [已验证版本的 Host 匹配实现](https://github.com/XTLS/Xray-core/blob/v26.10.21/transport/internet/internet.go) · [Mihomo VMess](https://wiki.metacubex.one/en/config/proxies/vmess/)

## 3. ACME 签发和续期

HTTP-01 用公网 TCP 80。使用 Certbot standalone 前确认端口空闲且公网可达，检查提供商和 VPS 两层防火墙。若已有 HTTP 服务，用该服务可安全提供的 webroot 验证或用 DNS-01；保留已有 HTTP 服务运行。DNS-01 自动续期可用官方 DNS 插件及仅允许目标 zone DNS 权限的令牌，凭据留在服务器私有文件，轮换后重新演练。无法用 80 或已有 HTTPS 重定向影响挑战时，先测实际路径再选替代方法。 签发或模拟续期前查对应续期配置和 `/etc/letsencrypt/renewal-hooks/`。Certbot 的 dry-run 默认也可能执行 pre/post hook，先确认它们不会停止或重启既有服务。额外启用 `--run-deploy-hooks` 时使用的是现有证书，照常检查正在提供的证书。

```bash
host=ws.example.com
sudo ss -H -lnt '( sport = :80 )'
sudo apt-get update
sudo apt-get install -y certbot
sudo certbot certonly --standalone --preferred-challenges http-01 -d "$host"
sudo openssl verify -verify_hostname "$host" -CApath /etc/ssl/certs \
  -untrusted "/etc/letsencrypt/live/$host/chain.pem" \
  "/etc/letsencrypt/live/$host/cert.pem"
sudo openssl x509 -in "/etc/letsencrypt/live/$host/cert.pem" -noout -issuer -enddate
sudo certbot certificates
systemctl is-enabled certbot.timer
systemctl is-active certbot.timer
sudo certbot renew --cert-name "$host" --dry-run
sudo ss -H -lnt '( sport = :80 )'
```

确认定时任务确实启用，并检查 Xray 运行身份读取证书与密钥的实际权限。保持密钥私有，用专属服务组或受控 deploy hook 解决可读路径，别改成全员可读。在对应版本支持时保留证书文件自动重载，例如 Xray 26.10.21 的 `oneTimeLoading: false` 模式按其实现重读文件。检查线上握手当前提供的叶证书，与签发文件比对序列号或指纹；演练通过只证明挑战和续期路径，不能证明服务已呈现下一张证书。 [Let's Encrypt 验证方式](https://letsencrypt.org/docs/challenge-types/) · [Certbot Standalone](https://eff-certbot.readthedocs.io/en/stable/using.html#standalone) · [Certbot Cloudflare 插件](https://certbot-dns-cloudflare.readthedocs.io/en/stable/) · [Xray 证书重载源代码](https://github.com/XTLS/Xray-core/blob/v26.10.21/transport/internet/tls/config.go#L97-L129)

```bash
host=ws.example.com
openssl s_client -connect "$host:8443" -servername "$host" \
  -verify_hostname "$host" -verify_return_error </dev/null
```

## 4. 另建橙云备用线路

完整复建包含 CDN 备用线路。用户单独要求 CDN，或希望改善特定网络的直连故障时，也可执行本节。灰云 `ws` 和原入站仍供直连，另建一级子域 `cdn.example.com`。有可用的灰云源站域名时，可建 **Proxied CNAME** 指向该域名；也可使用目标 VPS 的 Proxied A。Cloudflare 边缘 Universal SSL 应覆盖新一级子域，先确认 Active。有灰云源站域名时，备用路由避开客户端直拨源站，但不改变灰云记录可被公开查询的事实。 [Cloudflare 代理状态](https://developers.cloudflare.com/dns/proxy-status/) · [Universal SSL 覆盖范围](https://developers.cloudflare.com/ssl/edge-certificates/universal-ssl/limitations/#hostname-coverage)

| 一段连接 | 协议和端口 |
| --- | --- |
| 客户端到 Cloudflare 边缘 | HTTPS WebSocket，TCP 443 |
| Cloudflare 到 VPS | HTTPS WebSocket，示例 TCP 2053 |
| Certbot HTTP-01 | HTTP，VPS TCP 80 |
| 原 VLESS、Hysteria2、灰云 WS | 保留原 TCP 443、UDP 8443、TCP 8443 |

1. 先确认 TCP 2053 空闲且能回源，备份原入站。部署独立 VMess + WebSocket + TLS 入站，使用新子域的证书、Host、UUID 和路径。TCP 80 可用时，在橙云开启的状态核对 HTTP-01 能从边缘到 TCP 80；已有网站且要求零重启时优先用 DNS-01，或使用已经确认可直接提供挑战的 webroot。HTTPS 自动重定向影响挑战时，优先选按域名可验证的挑战处理或 DNS-01。部署后连同原网站一起复验。HTTPS 边缘使用标准端口 443 能与 VPS 原 VLESS 443 共存，源站端口必须显式区分。
2. 在 Cloudflare 建 **Origin Rule**，只匹配新子域的 HTTPS，设置 Destination Port 为 `2053`。用相同表达式建 **Configuration Rule**，SSL/TLS 选 `Strict`。保留 Host、SNI 和全区默认设置。Cloudflare Free 的端口重写和严格模式选项按现行文档、UI 验证；Host/SNI 覆写受计划限制。现有 3x-ui WS 只接受原 Host 时，原入站不适合直接挂上新的橙云名称。

   ```text
   (http.host eq "cdn.example.com" and ssl)
   ```

3. 回源稳定前先用限时独立 Xray 验证 TLS、WebSocket `101` 和 `CF-Ray`，以及实际 Mihomo 代理 HTTPS。通过后停止自己的临时实例，再按 [上线时核验](host-and-inbounds.md#上线时核验) 选择加载路径并回归实际已有的线路。用户要求原进程零重启且无法排除面板的重启回退时，在授权范围内继续用独立的持久单元承载新入站。模拟续期必须在完整橙云和规则启用状态下验证。若当前计划无法设置目的地端口且用户可接受替代外部端口，可核对 Cloudflare 支持的 HTTPS 端口后使用相同的外部和内部端口（例如 2053），再从实际网络验证。指定客户端只能用 443 时，这种改端口方案不能满足验收。通用 HTTP 代理不能直接代理 REALITY 或 Hysteria2 的 UDP。
4. 不覆盖可用旧客户端配置，生成带 CDN 节点的私有配置，回归客户端选择组。若需回退，只停用本次新增入站和两条该域名的规则；需要保留证书续期时核对 HTTP/DNS 挑战仍可用。确认当前启用状态和备份，不把回退操作写成全区开关。

[CDN 视频 02:33–06:26](https://www.youtube.com/watch?v=NnyG3DyZbN8&t=153s) · [Cloudflare WebSockets](https://developers.cloudflare.com/network/websockets/) · [支持端口](https://developers.cloudflare.com/fundamentals/reference/network-ports/) · [Origin Rules](https://developers.cloudflare.com/rules/origin-rules/examples/change-port/) · [按域名设置 Strict](https://developers.cloudflare.com/rules/configuration-rules/settings/#ssl) · [Full (strict)](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)

## 5. 分段排查

- DNS 正确却 TLS 失败，分别检查 Cloudflare 边缘证书与 VPS 证书的域名、时间、完整链和实际监听。橙云边缘证书成功还需验证 Strict 回源。
- `521/522` 检查目标端口、监听、两层防火墙和 Origin Rule；`525/526` 检查 TLS、SNI、证书链与 Strict；`404` 检查 WS Host、路径及回源对象。
- `101` 且 `CF-Ray` 说明握手经过 Cloudflare，`101` 后代理仍失败时检查 VMess UUID、加密、时间、维持连接及客户端实际网络。使用 [客户端和网络诊断](client-delivery.md) 验收。 [Cloudflare 错误诊断](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)
