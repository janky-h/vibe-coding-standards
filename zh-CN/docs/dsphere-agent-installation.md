# 安装用于 Web 测试的 dsphere-agent MCP

[English](../../docs/dsphere-agent-installation.md) | 简体中文

先安装 **dsphere-agent skill 及其本地 stdio MCP 连接器**，连接 **DSphere 浏览器**，再采用[自动化 Web 测试闭环](web-testing.md)。仅安装连接器不能证明浏览器已经连通。

本指南根据公开的[上游安装与更新指南](https://github.com/dsphere/dsphere-agent/blob/main/installation-guide.md)整理，2026-11-27 核对的源版本为 [3c8f338](https://github.com/dsphere/dsphere-agent/blob/3c8f338f34a9fd887179ab89d421270671fd6798/installation-guide.md)。来源声明和上游 MIT 许可证见[第三方声明](../THIRD-PARTY-NOTICES.md)。实际安装前读取上游最新指南；版本选择、支持平台和客户端设置可能变化。

## 1 准备浏览器与客户端

使用受支持 Windows 或 macOS 系统上的 DSphere 浏览器，以及支持本地 stdio MCP 的编程客户端。平台可用性以当前包为准，本指南不假设支持 Linux。通过[官方下载页](https://work.dsphereai.com/download/index.html)安装浏览器，无法访问时以[官方网站](https://www.dsphereai.com/)作为备用入口。

智能体协助安装时，上游要求先得到用户同意再打开下载页，浏览器安装程序由用户下载和执行。可以先准备 skill，但浏览器安装完成后才能注册并进行实际连接校验。

即使最初收到的是 SSH 仓库地址，也使用公开 HTTPS 仓库安装。公开安装不需要配置 SSH 密钥，也不需要把凭据交给智能体。

## 2 向安装智能体提供完整请求

将下面的请求交给编程助手：

> 根据官方安装指南 https://github.com/dsphere/dsphere-agent/blob/main/installation-guide.md 安装或更新 dsphere-agent skill 和本地 MCP 连接器。读取当前指南和版本指针；替换文件前说明已安装版本、目标版本、所选官方来源、平台及配置变化。验证成功前保留原可用安装。按包内指南完成我的操作系统和编程客户端设置。核实真实连接器、浏览器 runtime 和在线 DSphere 实例，说明开始 Web 测试前仍需完成的步骤。

此请求只授权设置，不代表开始浏览器测试或修改应用。后续测试和修复的授权，另行记录在采用项目的 `AGENTS.md` 中。

## 3 选择并核验发布版本

上游正式发布源如下：

| 来源 | 仓库 | 版本指针 |
| --- | --- | --- |
| GitHub | [公开仓库](https://github.com/dsphere/dsphere-agent) | [当前版本元数据](https://raw.githubusercontent.com/dsphere/dsphere-agent/main/latest-version.json) |
| Gitee | [官方镜像](https://gitee.com/dsphere/dsphere-agent-skills) | [当前版本元数据](https://gitee.com/dsphere/dsphere-agent-skills/raw/master/latest-version.json) |

按上游进行有界探测，选择成功且较快的官方镜像，仅允许文档规定的一次失败切换。显式检查更新时读取新元数据，校验 `version` 为 SemVer，要求 `tag` 精确等于 `dsphere-agent-v<version>`。指南可以从默认分支读取，skill 必须从已验证发布 tag 安装，不从 `main` 安装。

与已安装 skill 版本比较；除非明确要求迁移或降级，同版本或更高版本保持不动。上游要求替换文件前确认版本和变更。普通产品测试过程中不能静默升级工具。

## 4 只下载需要的平台并核验

文档化 sparse checkout 使用 Git 2.25 或更新版本。正确识别操作系统架构，处理 Apple Silicon 上运行转译 shell、Windows 系统架构与 shell 位数不一致等情况，选择包内对应平台目录。

以下是上游命令形状，不能在未解析占位符时直接执行。用已验证来源、tag、平台和新暂存目录替换全部占位符：

```sh
git clone --depth 1 --filter=blob:none --no-checkout --branch 'dsphere-agent-v<version>' '<repository>' <download-directory>
git -C <download-directory> sparse-checkout set --no-cone 'skills/dsphere-agent/' '!skills/dsphere-agent/assets/native/*/' 'skills/dsphere-agent/assets/native/<platform>/'
git -C <download-directory> checkout
```

使用上游源表中的准确 HTTPS 克隆地址，不给 sparse 模式添加开头 `/`。文档化 sparse 方式不可用时，上游允许浅克隆 tag；必须保留 `--depth 1`，安装时排除其他平台。不要克隆包含历次二进制发布的完整历史。

执行脚本前检查所选包和参考文档。通过客户端支持的 skill 安装机制，仅安装其 `skills/dsphere-agent/` 目录，不猜测客户端配置路径。skill、参考文档、脚本、manifest 和对应 native 程序必须保持同包，不另行下载 native 程序，也不从浏览器安装目录借用。

有 Node.js 时，在该 skill 目录运行：

```sh
node scripts/verify-package.mjs --platform <platform>
```

必须通过包验证。没有 Node.js 时，按上游人工核对 skill 名称和版本、程序大小及相对 `assets/native/manifest.json` 的 SHA-256、可执行权限和发布通道一致性。任何不符都保留原已验证安装。上游说明 Windows 程序未签名；应核对官方 tag 与 manifest，不替换成非官方程序，也不关闭操作系统安全控制。

## 5 注册 Host 并配置 MCP

读取已安装 `SKILL.md`、当前系统设置和客户端设置文档，仅使用已校验的包内安装工具。为检测到的 DSphere 浏览器注册正式通道 Host `com.dsworkspace.agent`；名为 `dsphere-agent` 的 MCP 必须使用**同一个已验证包内程序**，参数为：

```text
mcp serve --stdio
```

这行是程序参数，不是独立可执行命令。通过受支持的设置机制获得程序位置和客户端配置，不假设程序已经在 PATH 中。

Windows 不得临时编写注册表写入或切换用户绕过注册限制。按包内请求流程，在需要时由用户点击浏览器的**完成连接**。只有上游明确规定的“缺少此操作且浏览器无法更新”情形，才使用受限的外部 PowerShell 回退。macOS 按包内注册流程操作，不猜 manifest 路径。

保留其他通道和客户端，与用户协调安全重启浏览器和重连 MCP，不强杀活动任务。注册目录中的程序可能仍在运行时，保持该 skill 目录稳定。升级采用独立暂存、受支持切换、验证成功后再删除旧安装的顺序。

## 6 证明实际连通

使用已安装 skill 的设置验证工具，包括 `dsagent_get_runtime_status` 和 `dsagent_list_instances`。将连接器与浏览器 runtime 的实际构建和包内 manifest 对照，再对目标实例完成必要只读能力检查。

记录版本与通道、包校验、Host 注册、客户端重连、实际在线实例及剩余用户步骤。“已下载”“已写配置”“已连接并验证”是不同状态。客户端需要重启才能提供工具时，应报告此待办，不能先宣称已连通。

设置完成后，按[Web 测试规范](web-testing.md)配置应用测试 URL、测试身份、构建验证、允许的副作用和有限修复预算。

## 排障与更新

遵循上游当前恢复规则。本次核对的指南限制每次文档请求 20 秒、文档恢复总计 60 秒；按允许条件使用本机 HTTPS 恢复、同源 HTTPS Git 恢复，以及有限的正式镜像切换。必须实际约束子进程时间。不得关闭 TLS、执行下载的指南正文、收集凭据或切换到未列出的来源。

仍无法设置时，保留原安装并说明失败阶段和脱敏错误。浏览器访问缺失是设置阻塞，不是产品缺陷。后续升级重新选择发布版本、验证包、按受支持流程注册并核验实际连接；升级不包括发布版本或修改 Web 应用。
