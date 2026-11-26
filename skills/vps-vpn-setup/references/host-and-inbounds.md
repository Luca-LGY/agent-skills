# 新 VPS、3x-ui 与标准入站

## 1. 只读盘点

从当前厂商控制台、开通资料或已授权 SSH 别名核对实际 VPS 和主机密钥，再连目标。记录机房/网络、系统、架构、资源与可用地址族，确认安装包是否适合。厂商控制台的安全组、网络防火墙或 ACL 与 VPS 内的防火墙分别检查。盘点服务时只在私有会话检查完整监听，向用户报告地址类别、协议、端口和属主。不要公布源站 IP、进程命令行中的凭据或完整原始日志。

```bash
cat /etc/os-release
uname -r
uname -m
df -h /
free -h
sysctl net.ipv4.tcp_congestion_control
timedatectl
systemctl list-units --type=service --state=running --no-pager
systemctl show x-ui -p ActiveState -p MainPID -p ExecMainStartTimestamp
systemctl is-enabled x-ui
sudo systemctl status x-ui --no-pager
sudo ss -H -lntup
sudo ufw status verbose
sudo nft list ruleset
sudo iptables -S
sudo ip6tables -S
```

仅运行本机已安装的防火墙工具。UFW 显示 `inactive` 不足以排除 nftables、iptables 或提供商规则。检查现网 App、SSH、反向代理、容器、已有入站和证书正在做什么。记录面板及其 Xray 子进程的 PID 和启动时间，同时记下数据库或配置中现有入站的稳定字段，排除会正常变化的流量计数。检查端口时把监听地址和传输一起看。

| 角色 | 本次验证过的布局，可按实查调整 |
| --- | --- |
| SSH | TCP 22，沿用服务器已有端口 |
| 管理面板 | VPS `127.0.0.1:54321`，通过本机 SSH 隧道 |
| VLESS + REALITY | TCP 443 |
| Hysteria2 | UDP 8443 |
| 灰云域名 VMess + WebSocket + TLS | TCP 8443 |
| 橙云 CDN 备用入站 | 边缘 HTTPS TCP 443，回源 TCP 2053 |
| ACME HTTP-01 | TCP 80，Certbot standalone 只在验证时监听 |
| AnyTLS 独立方案 | 示例 TCP 9443，使用前重新检查 |

TCP 8443 与 UDP 8443 可以由系统同时使用，但仍要验证当前面板版本的端口冲突处理。已有 TCP 443 是 REALITY 时，WebSocket 或 Cloudflare 的回源不能直接占用那个监听。Xray 管理 API 和 3x-ui 管理端口维持环回。BBR 是读到的系统现况，按需调整，不把启用 BBR 当作必需或把单次测速归因于它。

## 2. 先备份

确认面板的实际数据库位置、存储类型、运行用户、service fragment 和 drop-in。默认 SQLite 要用在线一致性快照（SQLite backup API 或面板导出），避免在 WAL 活跃时直接复制单个数据库文件。PostgreSQL 则用版本匹配的、经校验的备份方式。另存相关 systemd 单元、配置和证书。若证书路径是符号链接，一并保存目标文件，例如 Certbot 的 `live/`、`archive/`、对应 `renewal/*.conf`，以及按恢复目标决定是否包括现有 ACME 账户材料。记录备份范围和权限，不在客户报告中附上传原始密钥档案。

```bash
sudo install -d -m 0700 /var/backups/3x-ui
backup=$(sudo mktemp -d /var/backups/3x-ui/pre-change-XXXXXX)
sudo python3 - "$backup" <<'PY'
import os
from pathlib import Path
import sqlite3
import sys

os.umask(0o077)
destination = Path(sys.argv[1], "x-ui.db")
with sqlite3.connect("file:/etc/x-ui/x-ui.db?mode=ro", uri=True) as source:
    with sqlite3.connect(destination) as saved:
        source.backup(saved)
        if saved.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
            raise SystemExit("SQLite integrity check failed")
print(destination)
PY
sudo stat -c '%a %n' "$backup" "$backup/x-ui.db"
```

快照中的已启用入站数和协议应与预期一致。用 `sudo tar -tzf <ARCHIVE>` 核对压缩归档的证书、私钥与配置是否齐全，备份目录 root 权限、异地保存用加密。需要整库恢复或升级时，先安排维护窗口、为当前状态再做一份快照，优先同主版本恢复，确认运行用户、证书路径、启动及实测。新入站失败时优先只回退本次新增项。 [3x-ui 备份与恢复](https://github.com/MHSanaei/3x-ui/blob/main/docs/content/docs/en/operations/backup-restore.mdx)

## 3. 安装、面板入口和升级

已有工作的面板先继续使用。新空机在核查架构并确认安装范围后，首选官方稳定发布与安装指南。下方依赖命令针对 Ubuntu/Debian；其他发行版按自身包管理器与官方兼容说明处理。已有系统按现有授权部署，不因示例环境重装或覆盖。曾验证的 Ubuntu 24.04 amd64 用 3x-ui v3.11.0，附带 Xray 26.10.21。这是可复现示例，新部署检查当前版本、发行说明及兼容性。正式包如有校验和，先从对应官方发布核对。旧教程的安装命令与版本是示例，别为了跟视频覆盖现有服务。 [3x-ui 安装](https://github.com/MHSanaei/3x-ui/wiki/Installation) · [官方发行版](https://github.com/MHSanaei/3x-ui/releases)

```bash
version=v3.11.0
workdir=$(mktemp -d)
sudo apt-get update
sudo apt-get install -y ca-certificates curl openssl
curl -fL "https://raw.githubusercontent.com/MHSanaei/3x-ui/$version/install.sh" \
  -o "$workdir/install.sh"
less "$workdir/install.sh"
sudo bash "$workdir/install.sh" "$version"
```

安装器会写配置和启动服务。与已有业务共存时，先看依赖的模拟安装结果（例如 `apt-get -s install <PACKAGES>`）、版本锁定、包管理器 hooks、自动服务重启机制和安装脚本将操作的单元。用户要求既有站点零重启时，只有能证实安装路径保留该站点才执行；否则完成可隔离部分并说明阻塞。为已有站点记录变更前后的真实 HTTP/TLS、相关 PID 和启动时间。使用唯一的管理员凭据。新装前确认管理端口在供应商或主机防火墙上不接受公网连接，再按已装版本配置面板仅绑定环回（例如 `127.0.0.1`）。用 `ss` 核对实际监听，并从授权的外部客户端验证管理端口无法直达、本机 SSH 转发能正常打开；SSH 隧道提供加密。先核对本机的本地端口是否空闲。实际面板地址有自定义路径时，把该路径补上。

```bash
ssh -NT -o ExitOnForwardFailure=yes -o ServerAliveInterval=30 \
  -L 127.0.0.1:54321:127.0.0.1:54321 my-vps
curl -q --noproxy '*' -I http://127.0.0.1:54321/
```

用 Safari 或其他本机浏览器访问 `http://127.0.0.1:54321/`。希望每次登录 Mac 自动可用时，先验证通过现有 SSH 别名或授权密钥可非交互建立隧道；再建独立 LaunchAgent 到 `~/Library/LaunchAgents/`，`ProgramArguments` 用 `/usr/bin/ssh`、`-NT`、`-o`、`BatchMode=yes`、`-o`、`ExitOnForwardFailure=yes`、`-o`、`ServerAliveInterval=30`、`-L`、本地转发串和主机别名。可用 `RunAtLoad`、`KeepAlive` 和限速重试，保留现有服务名和配置。用 `plutil -lint` 校验后 `launchctl bootstrap "gui/$(id -u)" <PLIST>`，用 `launchctl print "gui/$(id -u)/<LABEL>"` 和本机 HTTP 响应验证。现有可用 LaunchAgent 就沿用。密码和私钥内容不写 plist。

更新前查版本变化与备份，安排维护窗口。使用面板稳定版更新入口或服务器 `sudo x-ui` 的更新菜单；重查核心、监听、证书和真实客户端，每条旧线都测。不要把日常使用变成手动启动服务器，日常节点切换在客户端完成。 [官方稳定版](https://github.com/MHSanaei/3x-ui/releases/latest)

## 4. 选择并配置入站

### VLESS + REALITY

用面板当前支持的 VLESS、TCP（新版本界面也可能标为 Raw）、REALITY；给每个客户端独立随机 UUID，生成 REALITY 密钥对和 Short ID。选当前核心确认兼容、可从 VPS 访问的 TLS 目标，核对目标地址、端口与服务器名称。启用 Vision 的组合要与服务端和客户端的 `xtls-rprx-vision` 一致，并检查客户端 Xray/Mihomo 版本支持的 REALITY 公钥及扩展字段；只有现有部署明确需要并支持时才加入 `reality-opts.support-x25519mlkem768` 一类选项。客户端只需要公钥与所选短 ID、UUID、SNI、端口、正确的 flow 及客户端指纹设置。私钥留在服务器。 [3x-ui REALITY](https://github.com/MHSanaei/3x-ui/blob/v3.11.0/docs/content/docs/en/config/reality.mdx) · [Xray REALITY](https://xtls.github.io/en/config/transport.html#realityobject) · [Mihomo VLESS](https://wiki.metacubex.one/en/config/proxies/vless/)

### Hysteria2

先核对当前面板和核心列出了 Hysteria v2，部分版本 API 名称是 `hysteria`、版本字段选 v2。使用空闲 UDP（例如 8443），独立随机密码，证书 SNI 与客户端一致，ALPN 设置 `h3`。优先合法有效证书。如果用自签叶证书，按当前客户端的文档配置经可信渠道核对的 SHA-256 证书指纹，确认客户端实际拒绝错误指纹。客户端无法固定指纹时选可信证书。后续自签换证同步更新客户端指纹。公网客户端试连才能证实 UDP 线路，单纯的 UDP 端口扫描或服务器内监听不足以判断。 [3x-ui 入站](https://github.com/MHSanaei/3x-ui/blob/v3.11.0/docs/content/docs/en/config/inbounds.mdx) · [Mihomo Hysteria2](https://wiki.metacubex.one/en/config/proxies/hysteria2/) · [Mihomo TLS 指纹](https://wiki.metacubex.one/en/config/proxies/tls/#fingerprint)

### 上线时核验

准备独立配置与证书，用现场 Xray 可执行文件运行 `xray run -test -c <PATH>`。有必要时在空闲的目标端口用独立临时实例验证，给该实例限时，停止并确认释放端口后再通过现有面板创建。不要改面板生成的运行时文件绕过管理。按当前版本确认面板入站的热加载能力；例如 3x-ui v3.11.0 使用本机登录会话的 `/panel/api/inbounds/add`，可读 `/panel/api/inbounds/list` 如实核对。应用使用既定身份/CSRF 机制，保留凭据在当前受控会话。某些版本会先保存数据库，gRPC 热加载失败后再排队重启。先验证热加载条件，预计可能影响现有线路时向用户说明。API 超时或返回异常时，查数据库、API、服务日志和监听，确认是否已写入或已排队，再决定恢复动作。独立实例测试成功不能证明面板热加载没有重启回退。严格要求原进程零重启时，优先采用已核验无此回退的加载路径；否则在范围允许时用独立持久 systemd 单元运行新 Xray，独立用户、配置、证书读取权限和日志，仅管理该单元。若用户同时要求必须由原 3x-ui 管理，说明两项约束冲突并等待该决策。

上线后核对新增端口由预期进程监听、原入站稳定字段一致、面板与旧核心的 PID 和启动时间一致；若观察到重启，明确说明影响和实际回归结果。记录变更后的独立备份。用 [客户端和网络诊断](client-delivery.md) 做验证。 [3x-ui 入站 API](https://github.com/MHSanaei/3x-ui/blob/v3.11.0/docs/content/docs/en/reference/api/inbounds.mdx) · [v3.11.0 入站热加载回退源码](https://github.com/MHSanaei/3x-ui/blob/v3.11.0/internal/web/service/inbound.go#L1485-L1537) · [v3.11.0 控制器重启标记](https://github.com/MHSanaei/3x-ui/blob/v3.11.0/internal/web/controller/inbound.go#L156-L181)

## 5. 常见故障

- 本机面板打不开时核对本机隧道、`ExitOnForwardFailure`、LaunchAgent、访问路径，以及 VPS 环回监听。使用 `journalctl -u x-ui -n 80 --no-pager` 查启动或入站错误，分享前脱敏。
- TCP 能连接但 REALITY 握手失败，检查客户端版本、时间、SNI、目标、UUID、公钥、Short ID 和 flow。
- Hysteria2 超时先核对 UDP 端口、服务器防火墙、提供商防火墙和客户端网络是否允许 UDP，再核对 TLS SNI、指纹或 CA 及密码。
- 直连域名与 CDN 的 TLS、DNS 和证书诊断见 [域名和 CDN](domain-and-cdn.md)。
