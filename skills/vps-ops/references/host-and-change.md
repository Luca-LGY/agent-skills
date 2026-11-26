# 主机和变更

## 建立只读基线

用已获授权的主机别名或提供商服务详情确认目标。连接 SSH 时沿用可信的主机密钥；发现密钥变化先通过可信控制台核对指纹。保留现有会话，尤其是在诊断 SSH、路由或入站防火墙时。服务所在层可能是宿主机、容器、反向代理或外部托管面板，分别核对各层。SSH 调试输出、进程命令行、完整日志、供应商控制台防火墙在私有环境中读取。

下列以 Linux 和 systemd 为例。先确认服务名，非 systemd 环境使用现场的服务管理器。容器环境同时核对健康状态、端口发布和容器内的监听。

~~~bash
cat /etc/os-release
uname -rm
df -h /
df -i /
free -h
uptime
timedatectl status
systemctl list-units --type=service --state=running --no-pager
unit=x-ui.service
systemctl show "$unit" -p ActiveState -p SubState -p MainPID -p ExecMainStartTimestamp -p ControlGroup
systemctl show "$unit" -p FragmentPath -p DropInPaths -p User -p Group
systemctl is-enabled "$unit"
sudo journalctl -u "$unit" --since '30 min ago' --no-pager
sudo ss -H -lntup
ip -brief address
ip route show
ip -6 route show
~~~

按现场已安装组件选择 `sudo nft list ruleset`、`sudo iptables -S`、`sudo ip6tables -S`、`sudo ufw status verbose` 或 `sudo firewall-cmd --list-all-zones`。如果系统用 nftables 兼容层或容器网络，核查实际生效链、默认策略、转发和映射。供应商控制台的云防火墙、安全组、动态 IP 或 NAT 是独立的一层。UFW 显示 inactive 时继续检查现场仍可能生效的规则。诊断定时任务或日志异常时核查磁盘、inode、系统时钟和挂载状态。[systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) · [nftables](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page)

按监听地址、传输协议和端口三项比对。管理端口优先环回或已有受控管理网络。22、443、8443、54321、2053 和 9443 都只是常见例子，以现场实查为准。TCP 8443 与 UDP 8443 可在系统上同时监听，面板自身的端口限制仍须查当前版本。环回、全地址、IPv4/IPv6、容器宿主转发及云防火墙各需独立核查。记录面板和代理核心各自 PID、启动时间、监听和相关入站稳定字段，排除流量计数等自然变化。对子进程可从服务的 cgroup 确认归属，再私下用 `ps -o pid,ppid,lstart,comm -p <PID>` 读取进程状态。

## SSH 与现有管理面板

先通过提供商控制台核对实例状态，再分开验证本机至 SSH 的 TCP、认证、服务端环回监听和本机转发。如果确定需修复 SSH 配置，先核对配置来源与现场的 `sshd -t`，保留当前会话或可信控制台，从第二个会话实测再关闭旧会话。按现场服务名和发行版文档选择受控的重新加载。出现网络冲突时保留管理通道并先报告影响。

3x-ui 等面板在 VPS 上已有环回监听时，可用本机转发。以下端口、别名和自定义访问路径按实际值替换。绑定本机环回可以避免把转发开放给局域网。

~~~bash
ssh -NT -o ExitOnForwardFailure=yes -o ServerAliveInterval=30 \
  -L 127.0.0.1:54321:127.0.0.1:54321 my-vps
~~~

在另一个本机终端运行 `curl -q --noproxy '*' -I http://127.0.0.1:54321/`，按面板真实登录路径确认响应。浏览器使用该环回地址。公用代理、旧本地监听或自定义面板路径可能造成误判。macOS 如已有 LaunchAgent，先用 `launchctl print "gui/$(id -u)/<LABEL>"` 与本地请求联合验证。新建登录自启只在用户确有需要时执行，继续用已授权的非交互 SSH 认证和独立服务名，用 `plutil -lint` 校验，密码与私钥内容留在原凭据机制。[OpenSSH 客户端手册](https://man.openbsd.org/ssh)

## 备份与恢复

确认数据库路径、格式、运行用户以及服务和容器读取的配置。优先面板的正规导出或存储引擎的一致性备份。运行中的 SQLite 可能使用 WAL，用在线备份接口取得快照。PostgreSQL 可按服务端版本选择兼容的 `pg_dump --format=custom`，检查 `pg_restore --list` 并在隔离库试恢复。还要保留所需的配置、单元与 drop-in、反向代理规则和证书对应文件。

下面展示用于授权变更的 SQLite 快照。替换源数据库路径，确认备份目录所在卷有足够空间、可控制权限。示例不依赖特定表结构。

~~~bash
database=/etc/x-ui/x-ui.db
backup=$(sudo mktemp -d /var/backups/vps-ops.pre.XXXXXX)
sudo python3 - "$database" "$backup/state.sqlite" <<'PY'
import os
from pathlib import Path
import sqlite3
import sys

os.umask(0o077)
source, dest = map(Path, sys.argv[1:])
if dest.exists():
    raise SystemExit("choose a new backup destination")
with sqlite3.connect(source.resolve(strict=True).as_uri() + "?mode=ro", uri=True) as live:
    with sqlite3.connect(dest) as copy:
        live.backup(copy)
        if copy.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
            raise SystemExit("backup integrity check failed")
print(dest)
PY
sudo stat -c '%a %n' "$backup" "$backup/state.sqlite"
~~~

私下核对关键对象和记录数，检查备份归档目录清单与校验和，包含证书符号链接及所指文件。Certbot 的 `live/`、`archive/`、对应 `renewal/*.conf` 和需要时的 ACME 账户材料要能恢复成一致布局。保存限制权限的本地备份；额外异地副本按授权用加密存储。恢复前再取当前可回退快照，使用相同或受支持的兼容版本在隔离位置校验；活动数据库整库替换按软件恢复手册在维护窗口进行。只影响本次新增项时优先定点回退。恢复后核对服务用户、挂载权限、监听、证书及实际客户端。[SQLite 在线备份](https://www.sqlite.org/backup.html) · [PostgreSQL 转储](https://www.postgresql.org/docs/current/app-pgdump.html) · [3x-ui 备份恢复](https://github.com/MHSanaei/3x-ui/blob/main/docs/content/docs/en/operations/backup-restore.mdx)

## 更新、热加载与回归

- 比对现装版本和官方稳定渠道的发行说明。判断新版本是否包含数据库迁移、配置格式变化、连接中断或系统重启。Ubuntu/Debian 可用 `apt-get -s upgrade` 先看本地包索引下的拟议变化；RPM 或容器使用各自工具。记录锁定版本、镜像与回退包。获得范围内授权再更新应用或系统。
- 在维护窗口按应用正确的更新入口进行。例如已装 3x-ui 时用官方支持的稳定版入口或维护菜单，避免不同来源的安装器覆盖配置。证书续期引起的 reload 另外核对实际是否保留现有进程或连接。
- Xray 可在私密本地先对准备好的配置运行 `xray run -test -c <PATH>`。面板拥有运行时配置时从面板自己的管理接口修改。不同版本的入站操作可能先写数据库，热加载失败后再排队重启 Xray。严格零重启时，先从现用版本的文档、源码或隔离试验确认没有这种回退。高风险或依赖不清时可在授权范围用不冲突的独立实例验证并部署，或把影响原服务的步骤留到维护窗口。
- API 超时、失败或并发变更先核对数据库/API 状态、服务日志、待处理的动作和监听，确定是否已经部分应用。变更后检查版本、原入站稳定字段、进程 PID/启动时间和端口。旧入站与本次变更路径分别真实访问 HTTPS，报告观察到的重启、影响与回退结果。[3x-ui 稳定发行](https://github.com/MHSanaei/3x-ui/releases/latest) · [3x-ui 入站 API 示例](https://github.com/MHSanaei/3x-ui/blob/v3.11.0/docs/content/docs/en/reference/api/inbounds.mdx) · [v3.11.0 热加载回退示例](https://github.com/MHSanaei/3x-ui/blob/v3.11.0/internal/web/service/inbound.go#L1485-L1537) · [客户端回归](client-and-routing.md)
