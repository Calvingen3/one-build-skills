---
name: ob-start
description: Run the complete ONE BUILD software development workflow end-to-end from project setup through user stories, product design, tech solution, UI design system, milestones, and multi-model 4-role team delivery. Use when starting a product from zero with ONE BUILD.
---

# ONE BUILD 全流程启动器（ob-start）

按顺序驱动完整的 ONE BUILD 研发流程，从项目建设一直推进到多模型四角色团队交付。

## 核心纪律

1. **严格守住阶段门禁**：每完成一个阶段，必须完成**用户明确确认 → 写入事实文档 → 回读校验**后，暂停等待用户同意，才进入下一阶段。绝不跳过讨论直接批量生成后续文档，绝不提前写业务代码。
2. **单一事实来源（SSOT）**：所有经用户确认的结论只在其责任文档维护，后续阶段通过链接和稳定编号（`US-xxx`、`M1`）引用，不重复复制。
3. **区分建议与结论**：AI 提出的建议与用户明确确认的结论必须清晰区分；未经确认的内容不写入事实文档。
4. **上下文保鲜**：前置文档较长时，在每个阶段**落盘并回读完毕**的节点，可提醒用户按需使用 `/compact` 或新开会话衔接下一阶段（事实文档已持久化在 `docs/facts/` 与 `docs/spec/`，不丢状态）。

## 标准阶段路线

开始前先快速检查当前目录：若项目已部分完成，不要重复造轮子，参考 `/ob-ask` 的状态判定从第一个未完成阶段接续；若为全新项目，按以下顺序逐段执行：

### 阶段 1：项目建设（执行 `/ob-init`）
- 建立目录骨架（`README.md`、`AGENTS.md`、`docs/facts/`、`docs/spec/`、`docs/工程规则.md`、`src/` 与根目录单一 Git 仓库，或按需启用 `src/` 商业分仓模式）。
- **门禁**：展示目录结构、工程规则、本地 Git 与远端真实状态，暂停等用户确认进入产品讨论。

### 阶段 2：用户故事与优先级（执行 `/ob-stories`）
- 确认产品目标与角色，逐角色梳理带稳定编号（`US-001`）的用户故事，讨论 P0–P2 优先级。
- **门禁**：汇总故事表经用户明确确认 → 写入 `docs/facts/user-stories.md` → 回读核对一致后暂停。

### 阶段 3：产品功能与页面结构（执行 `/ob-product`）
- 按 P0 → P1/P2 梳理功能清单、页面职责、导航层级与关键使用路径，核对 P0 闭环。
- **门禁**：汇总经用户确认 → 写入 `docs/facts/product-functions.md` 与 `docs/facts/page-structure.md` → 回读核对一致后暂停。

### 阶段 4：技术方案与 UI 规范（执行 `/ob-tech` 与 `/ob-ui`）
- **4A 技术方案（`/ob-tech`）**：技术选型、整体架构、必要时数据库设计；重大方案启用 **Claude + Gemini 双轨独立出方案**，主控核实合并后交用户拍板 → 写入 `docs/facts/technical-solution.md`（及 `database-schema.md`）。
- **4B UI 视觉与 `DESIGN.md`（`/ob-ui`，有界面项目执行）**：定视觉方向 → 查 24 个资源库选组件并跑通一页真实页面验证 → 沉淀 `DESIGN.md` 并链接进 `AGENTS.md`。
- **门禁**：两项（或适用项）均经用户确认并回读校验后暂停。

### 阶段 5：开发里程碑（执行 `/ob-milestones`）
- 结合 P0 核心流程、依赖关系与关键技术验证，排出 `M1`/`M2` 里程碑的目标、范围、前置条件、交付结果与完成条件。
- **门禁**：整份计划经用户确认 → 写入 `docs/spec/milestones.md` → 回读校验后暂停。

### 阶段 6：组建四角色多模型产研团队进入交付（执行 `/ob-team`）
- 按**模式 B（四窗口可视化，默认）**或**模式 A（Orca 自动编排）**组建产品 / 研发 / 测试 / Git 管理团队，并按模型特长分工（Claude / Gemini / Codex）。
- 进入交付闭环后，用户只需在 **4 个关键节点**出手：定里程碑与版本号 → 审原型 → 签发 SPEC → 整版亲自验收放行合入 `main`。

## 执行方式

- 当用户调用 `/ob-start` 时，先确认当前目录所处阶段并汇报预计路线。
- 每次只专注执行**当前一个阶段**对应的独立 Skill 完整步骤，严格达到该阶段的完成标准后再提示用户进入下一阶段。
