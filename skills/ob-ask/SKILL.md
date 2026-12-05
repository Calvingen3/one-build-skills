---
name: ob-ask
description: Diagnose a project's current state (greenfield or mid-flight/inherited) and route to the right ONE BUILD (`ob-*`) skill next. Use when unsure which `ob-*` skill to run, resuming work, or adopting ONE BUILD on an existing codebase.
---

# ONE BUILD 流程路由（ob-ask）

根据项目现场状态判断当前处于哪一阶段，并指出下一步应该调用的 `ob-*` Skill。既适用于从零启动，也适用于中途接手或半路引入规范的老项目。

## 第一步：扫描当前项目现场

只读检查项目根目录（不修改任何文件），核对以下证据：

1. **基础入口与规则**：`README.md`、`AGENTS.md`、`docs/工程规则.md`
2. **Git 仓库位置**：是否存在根目录 `.git`（默认根仓统一模式）或 `src/.git`（可选商业分仓模式）
3. **产品事实文档（`docs/facts/`）**：
   - 用户故事与优先级：`user-stories.md`（或同类文件）
   - 产品功能清单：`product-functions.md`
   - 页面结构与路径：`page-structure.md`
   - 技术方案与数据结构：`technical-solution.md`、`database-schema.md`
4. **视觉规范**：`DESIGN.md`（或 `docs/facts/DESIGN.md`）
5. **规划与规格（`docs/spec/`，若已有 `docs/Spec/` 则沿用）**：
   - 里程碑：`milestones.md`
   - 具体任务 SPEC：是否已有各版本/功能 SPEC 文件
6. **团队与版本交付**：`AGENTS.md` 中是否已登记「团队成员」表（产品 / 研发 / 测试 / Git 管理）、是否存在 `docs/版本记录.md` 或 `release/*` 分支

## 第二步：对照阶段地图判定下一步

### 主流程（从零到交付）

| 阶段 | 缺失信号 | 推荐 Skill | 一句话说明 |
| :--- | :--- | :--- | :--- |
| **全程启动** | 全新空目录，想从头一步步走到交付 | **`/ob-start`** | 总控入口，按阶段依次推进并守住每个人工确认门禁 |
| **01 项目建设** | 缺少 `AGENTS.md`、`docs/工程规则.md`、`docs/facts/`、`docs/spec/` 或未初始化 Git | **`/ob-init`** | 建立目录规范、工程规则与根仓 Git（或可选 `src/` 分仓） |
| **02 用户故事** | 无已确认用户故事或无 P0–P2 优先级 | **`/ob-stories`** | 按角色梳理 `US-xxx` 故事并讨论 P0–P2 优先级 |
| **03 功能与页面** | 有故事，但缺功能清单、页面结构或关键使用路径 | **`/ob-product`** | 梳理功能清单、页面层级与 P0 闭环路径 |
| **04 技术方案** | 有功能与页面，但缺技术选型、架构或数据库设计 | **`/ob-tech`** | 定技术选型与架构（大方案支持 Claude + Gemini 双轨盲评） |
| **UI 视觉规范** | 前端/界面项目尚无 `DESIGN.md` 或视觉方向未定 | **`/ob-ui`** | 查 24 个精选 UI 资源、实做一页验证并沉淀 `DESIGN.md` |
| **05 开发里程碑** | 事实文档已齐，尚无 `M1`/`M2` 开发顺序与验收计划 | **`/ob-milestones`** | 排出里程碑顺序、依赖与可检查的完成条件 |
| **四角色多模型交付** | 里程碑和视觉文档已就绪，准备进入原型 → SPEC → 开发 → 审查 → 测试 → 发布 | **`/ob-team`** | 组建产品 / 研发 / 测试 / Git 管理四角色团队（支持四窗口模式与 Orca 编排，按模型特长分工） |

> 顺序提示：`ob-ui` 可在 `ob-product` 之后、`ob-milestones` 之前或与 `ob-tech` 并行完成；后端/纯 CLI 项目无界面时可跳过 `ob-ui`。

### 中途接手 / 老项目引入路线

如果项目**已有代码**但缺少 ONE BUILD 文档，不要推倒重来，按以下补齐路径建议：

1. **先补骨架，保留现有布局**：运行 `/ob-init` 建立 `AGENTS.md`、`docs/facts/`、`docs/spec/` 和 `docs/工程规则.md`；如根目录已有 `.git`，保留原有仓库结构，不强行搬迁源码。
2. **按当前紧迫需求切入**：
   - 想做**新版本 / 大改版**：补核心事实（`/ob-stories` → `/ob-product` → `/ob-tech` 仅补增量）→ `/ob-milestones` → `/ob-team`。
   - 已有清晰需求、要**立刻修 Bug 或加单功能**：直接进 `/ob-team`（产品 Agent 写单任务 SPEC → 研发在独立 worktree 实现 → Codex 分级审查与测试 → Git 管理合并）。
   - 页面视觉混乱、想**统一界面风格**：直接跑 `/ob-ui` 沉淀 `DESIGN.md`。

## 第三步：输出诊断结论

向用户简洁汇报以下 4 项（不要直接动手改项目文件，等用户确认后再执行）：

1. **已就绪**：检测到的关键文档、仓库位置与当前进度。
2. **缺口**：下一步推进前缺少的关键事实或文件。
3. **推荐下一步**：明确给出 1 个最优先的 `/ob-*` Skill 及理由（如有可选分支，最多列 1 个备选）。
4. **补充提醒**：若涉及进入 `/ob-team`，提醒确认产品 Agent 所用客户端是否已安装 `open-artifact`（`design` 类型，原 `baoyu-design`）与 `to-spec`（如需原型与 SPEC 流程）。
