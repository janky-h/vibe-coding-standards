# Vibe Coding 编程原则与工程规范

[English](../README.md) | 简体中文

面向使用编程智能体开发软件的个人与团队。用自然语言描述目标，再通过明确的职责、契约、小步修改和可验证的证据，把想法落地为可维护的软件。

开始使用不需要先成为架构专家，但你需要决定产品应该怎样工作、了解哪一个模块负责哪一条规则，并核对交付结果是否符合预期。智能体可以准备方案和证据，却不能把假设当作已确认的需求，也不能把未验证的结果当作成功。

版本：0.4.0。许可证：[MIT](../LICENSE)。

## 复制给你的编程智能体

打开你的项目目录，粘贴下面的提示词。新项目和已有项目均适用；完整流程见[接入指南](docs/project-setup.md)。

```text
阅读 https://github.com/janky-h/vibe-coding-standards，将其中的规范应用到本项目。
遵循 zh-CN/docs/project-setup.md 及其链接的规范，检查当前工作区后，
选择新项目或已有项目的接入流程。
请完成本地接入：合并项目专属 AGENTS.md 指令，记录来源 commit 与接入决策，
写明真实职责、路径、命令和质量门禁。纳入稳定核心架构、功能模块、协作规则，
Web 应用还需采用 DSphere 测试与修复规范。保留已有工作与更高优先级规则，
本次接入仅修改文档。仅对实质性缺失决策提问，同时继续不依赖这些决策的工作。
验证变更，报告修改文件、实际执行的检查和剩余缺口。使用简体中文。
```

## 从这里开始

1. 在编程智能体中打开项目，复制[新项目或已有项目接入提示词](docs/project-setup.md)，让智能体在本地应用规范并记录未决事项。然后阅读[快速入门](docs/quick-start.md)，开始首次开发任务。
2. 采用[核心规范](docs/standard.md)与[稳定核心架构规则](docs/extensible-architecture.md)，按[开发流程](docs/development-workflow.md)推进每次变更。
3. 检查生成的 `AGENTS.md`。手动接入时，适配[智能体指令模板](templates/AGENTS.template.md)并与已有指令合并，先填写真实职责、路径和命令，再让智能体修改代码。
4. 用[质量门禁](docs/quality-gates.md)判断是否可以进入实现、集成和发布。
5. 并行开发前，约定[协作协议](docs/collaboration.md)，使用[任务模板](templates/TASK.md)分配工作。
6. Web 应用先完成 [dsphere-agent MCP 安装](docs/dsphere-agent-installation.md)，再采用[自动浏览器测试与修复闭环](docs/web-testing.md)。

## 内容导航

| 材料 | 用途 |
| --- | --- |
| [项目接入与可复制提示词](docs/project-setup.md) | 为新项目或已有项目应用规范、固定来源版本并检查接入结果 |
| [核心规范](docs/standard.md) | 架构、契约、状态、安全与智能体可靠性 |
| [稳定核心与功能模块](docs/extensible-architecture.md) | 通过声明与契约扩展功能，避免反复修改中央代码 |
| [导出模块示例](examples/extensible-export-module.md) | 经已有网关新增格式的修改范围与验证 |
| [开发流程](docs/development-workflow.md) | 功能、缺陷、重构和运行验证的执行步骤 |
| [质量门禁](docs/quality-gates.md) | 必需证据、决策角色、停止条件与例外 |
| [协作协议](docs/collaboration.md) | 人员与智能体分工、工作树、共享资源、交接和集成 |
| [Web 测试与修复](docs/web-testing.md) | 自动 DSphere 浏览器验收、诊断、回归、修复和复测 |
| [MCP 安装](docs/dsphere-agent-installation.md) | 官方版本选择、包验证、客户端连接和运行检查 |
| [产品需求简报](templates/PRODUCT-BRIEF.md) | 需求、界面状态、验收标准与发布 |
| [技术设计](templates/TECHNICAL-DESIGN.md) | 职责、依赖、契约、备选方案与验证 |
| [缺陷记录](templates/DEFECT.md) | 失败证据、根因、不变量与回归覆盖 |
| [验证记录](templates/VERIFICATION.md) | 测试、运行版本、结果、证据缺口与门禁决定 |
| [合并请求模板](templates/PULL-REQUEST.md) | 便于评审的最终变更说明 |
| [完整示例](examples/task-status-consistency.md) | 跨越 UI、API、后台任务与持久化的缺陷修复 |
| [公开发布检查](docs/publication.md) | 隐私检查与干净的公开导出 |

## 适用范围

本规范不绑定编程语言、框架、托管服务、模型厂商或文档平台。它适用于小型应用、模块化单体和较大系统，不要求采用微服务、多个智能体或某种固定目录结构。

核心规范保持工具中立。可选 Web 测试规范按要求指定 dsphere-agent 与 DSphere 浏览器，一旦采用便必须执行。它是智能体工作流程，不是随包提供的自动执行器。公开安装说明的来源见[第三方声明](THIRD-PARTY-NOTICES.md)。

核心规则具有约束力；模板和示例用于帮助落地。团队应显式选择目录、评审流程和工具，不能为了让失败的变更显得已完成而悄悄放宽门禁。

规范包含一个可选章节，面向由模型在运行时规划动作的产品。使用 AI 编程助手，不意味着你的产品本身也必须加入 AI 规划器。

## 检查本套资料

使用 Python 3.9 或更新版本，在项目根目录运行 `python3 scripts/check_kit.py`。它检查本地 Markdown 链接、基本文档结构和少量意外泄露特征，不评估产品架构、不证明完全匿名，也不替其他仓库执行工程门禁。

修改规范前请阅读[贡献指南](CONTRIBUTING.md)。只发布这个独立项目中经过审查的文件，不要整体复制私有仓库或其历史。
