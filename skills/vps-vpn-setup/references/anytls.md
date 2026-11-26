# 独立 AnyTLS 预案

按实际 3x-ui 和底层核心的版本核对原生支持。已验证的 3x-ui v3.11.0 没有 AnyTLS 原生入站。用户只要独立方案时交付本页对应步骤，把状态标为预案；明确要求上线时才安装和监听。独立 sing-box 实例使用自己的配置、证书权限、认证和端口，继续保留 Xray 进程及旧入站。 [3x-ui 协议列表](https://github.com/MHSanaei/3x-ui/blob/v3.11.0/docs/content/docs/en/config/inbounds.mdx) · [sing-box AnyTLS](https://sing-box.sagernet.org/configuration/inbound/anytls/)

1. 检查 TCP 9443（示例）是否空闲，核对 VPS 和提供商入站规则。使用官方发布或已验证签名的 APT 源。查已有 sing-box 实例、单元和配置路径后再安装。 [sing-box 官方 APT 安装](https://sing-box.sagernet.org/installation/package-manager/#repository-installation)
2. 给独立域名准备有效的证书，或对可固定指纹的客户端使用已验证的自签叶证书。创建独立随机密码。运行用户必须能读自己的密钥和配置，按实际服务用户和组使用 `0600` 或必要的 `0640`。保持其他服务的密钥权限与路径。
3. 将配置写入服务实际读取的路径。以下是 `/etc/sing-box/anytls.json` 示例，替换认证占位符，确认上线时的监听地址与访问范围。发行包带有模板单元时先检查 `systemctl cat sing-box@anytls`，确认该实例确实加载 `anytls.json`。模板缺失时以当前官方单元为参考建立独立最小服务，保留其他单元。 [sing-box 实例单元](https://github.com/SagerNet/sing-box/blob/stable/release/config/sing-box%40.service) · [sing-box TLS](https://sing-box.sagernet.org/configuration/shared/tls/)

```json
{
  "inbounds": [
    {
      "type": "anytls",
      "tag": "anytls",
      "listen": "0.0.0.0",
      "listen_port": 9443,
      "users": [
        { "name": "personal", "password": "<GENERATED_PASSWORD>" }
      ],
      "tls": {
        "enabled": true,
        "certificate_path": "/etc/sing-box/tls/anytls.crt",
        "key_path": "/etc/sing-box/tls/anytls.key"
      }
    }
  ],
  "outbounds": [
    { "type": "direct", "tag": "direct" }
  ]
}
```

```bash
sudo ss -H -lnt '( sport = :9443 )'
sudo sing-box check -c /etc/sing-box/anytls.json
systemctl cat sing-box@anytls
sudo systemctl enable --now sing-box@anytls
sudo systemctl status sing-box@anytls --no-pager
sudo journalctl -u sing-box@anytls -n 50 --no-pager
```

4. 客户端用支持 `type: anytls` 的 Mihomo，配置服务器、TCP 端口、独立密码及 TLS SNI。自签证书需要客户端支持且正确校验证书指纹。用新配置真实访问 HTTPS、核对出口，复测旧线路，核对旧进程未被改动。备份 AnyTLS 的独立配置、单元和相关证书并记录续期、更新方式。回退时只停止本次独立的 sing-box 实例，并按需撤销明确为它新增的防火墙规则。 [Mihomo AnyTLS](https://wiki.metacubex.one/en/config/proxies/anytls/)
