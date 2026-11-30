---
name: ob-team
description: Assemble and run the ONE BUILD 4-role multi-model product & engineering team (Product, Dev, QA/Review, Git Manager) using optimal models (Claude, Gemini, Codex) in either 4-window visual mode (default) or Orca orchestrated mode. Use when entering implementation and delivery for a milestone.
---

# 四角色多模型产研团队（ob-team）

在同一个项目下组建 **产品 / 研发 / 测试 / Git 管理** 四角色团队，结合各模型最强特长协同交付。你只需要在 **4 个关键节点**出手，中间的原型、SPEC、开发、分级审查、测试、分支合并与版本记录由团队接力完成。

## 参考资料索引（按需加载）

- **多模型性格分工、双轨方案、文案顾问、派活阈值、分级审查与硬检查规则**：[`references/multi-model-rules.md`](./references/multi-model-rules.md)
- **Orca 跨 Agent 调度与模式 A/B 操作指南**：[`references/orca-dispatch.md`](./references/orca-dispatch.md)
- **四角色开箱即用提示词**：
  - 产品 Agent（推荐 Claude + Gemini 顾问）：[`references/roles/product.md`](./references/roles/product.md)
  - 研发 Agent（推荐 Claude 前端/总控 + Codex 后端/算法）：[`references/roles/dev.md`](./references/roles/dev.md)
  - 测试 Agent（推荐 Codex 审查/实测 + Claude 复核视觉）：[`references/roles/qa.md`](./references/roles/qa.md)
  - Git 管理 Agent（独立版本与分支管家）：[`references/roles/git.md`](./references/roles/git.md)

## 启动前检查

开始建团队前，先核对项目根目录是否具备以下前置条件（缺少时提示用户，不替用户跳过）：

1. **产品事实与里程碑**：`docs/facts/`（至少含用户故事/功能清单/技术方案）与 `docs/spec/milestones.md`（若项目沿用 `docs/Spec/` 则尊重已有目录）。
2. **视觉风格文档**：有界面项目需已具备 `DESIGN.md`（可由 `/ob-ui` 生成）。
3. **项目目录**：上述文档均位于当前项目文件夹；尚未初始化 Git 没关系，Git 管理 Agent 会负责初始化。
4. **产品 Agent 推荐配套 Skill**：
   - `baoyu-design`：画原型图，出图快、规整（来源：`github.com/JimLiu/open-artifact`）
   - `to-spec`：把讨论沉淀为标准 SPEC（来源：`github.com/mattpocock/skills`）

## 两种运行模式

### 模式 B：四窗口可视化模式（默认推荐）

适合希望**一眼看见每个角色在干什么、干到哪一步**的场景，同时保持只与「产品」窗口对话的低心智负担：

1. 在 Orca（或支持跨会话通信的 Claude Code / Codex 客户端）同一项目下，新建 4 个会话窗口，分别命名为 **`产品`**、**`研发`**、**`测试`**、**`Git 管理`**。
2. **按最优模型启动各窗口**（详见 [`references/multi-model-rules.md`](./references/multi-model-rules.md)）：
   - **`产品`** → **Claude**（需要大方案双轨或文案复审时，通过 Orca 按需拉起 **Gemini** 只读顾问）
   - **`研发`** → **Claude**（处理前端、视觉、小修与页面联调；遇到接口定死的成块后端/算法/硬 Bug 时，按派活阈值通过 Orca 派给 **Codex**）
   - **`测试`** → **Codex**（负责分级 Code Review + 功能/浏览器实测；必要时请 Claude 复核视觉还原度）
   - **`Git 管理`** → 独立会话（Claude / Codex 均可，严守分支与合并门禁）
3. 将 `references/roles/` 下对应的 4 段提示词原样发给 4 个会话（如用户正在使用本 Skill，主动读取并输出这 4 段完整提示词或帮助在 `AGENTS.md` 建好「团队成员」空表）。
4. 四个会话各自把「角色｜模型/Agent｜会话 ID｜负责什么｜不负责什么」登记到项目根目录 `AGENTS.md` 并回复「登记完了」，团队即建好。
5. 回到 **`产品`** 会话对它说：**「我们开始做第一个里程碑。」** 之后你主要只和产品窗口对话。

### 模式 A：Orca 全自动编排模式（可选进阶）

若你不想手工开 4 个窗口，可只保留一个 **产品/总控（Claude）** 主窗口，由主控通过 `orca orchestration` 动态拉起研发、Codex 后端/审查、Gemini 顾问及独立 Git 任务。具体命令与衔接规则见 [`references/orca-dispatch.md`](./references/orca-dispatch.md)。

## 你只需在 4 个节点出手

1. **定范围与版本**：和产品 Agent 确认本次里程碑、版本号（如 `0.1.0`）和功能点。
2. **审原型**：检查原型图，确认无多余按钮和解释性文案、核心功能摆在最显眼位置，改到满意为止。
3. **签发 SPEC**：看过 `docs/spec/` 下的需求规格说明书后，对产品 Agent 说：**「说明书没问题，可以推进开发了。」**
4. **整版亲自验收**：收到产品 Agent 通知后亲自点击走一遍产品；确认无误说出**「验收通过」**，版本分支才允许合入 `main` 并打标签。

## 一次完整的流转闭环

1. **你 + 产品（Claude）**：确定里程碑与版本号（如 `0.1.0`），梳理功能点。
2. **产品（Claude）+ 文案顾问（Gemini，可选）**：用 `baoyu-design` 画原型并精简文案，你检查并改到满意。
3. **产品（Claude）**：用 `to-spec` 写 SPEC 存入 `docs/spec/`，你说「说明书没问题，可以推进开发了」。
4. **产品 → 研发**：交出 SPEC。
5. **研发 → Git 管理**：申请从版本分支（`release/0.1.0`）拉出功能分支（如 `feature/0.1.0-login`）与独立工作树；Git 管理建好后回告位置。
6. **研发（Claude + 按需 Codex 后端）**：在工作树中按 SPEC 与 `DESIGN.md` 实现 → 走「改全与核实」自检 → 提交并交测试。
7. **测试（Codex + 必要时视觉复核）**：先过**分级 Code Review（阻断 vs 建议，最多 2 轮熔断）**，再按 SPEC 与 `DESIGN.md` 实际运行点击验收；不通过打回研发（研发修复并把同类错固化成硬检查）；通过后通知 Git 管理。
8. **Git 管理 → 产品**：将功能分支合并进版本分支、清理对应工作树，通知产品核对版本进度。
9. **整版回归 → 人工验收 → 合入主分支**：本版本功能全部合并后，测试在版本分支做整版串测 → 通知产品请你亲自验收 → 你说「验收通过」→ Git 管理合入 `main`、打标 `v0.1.0` 并更新 `docs/版本记录.md`。

> 第 4–8 步并行推进时，你可以继续在产品窗口设计下一个功能。

## 调用本 Skill 时怎么响应用户

1. 先检查项目前置文档状态（`AGENTS.md`、`docs/facts/`、`docs/spec/milestones.md`、`DESIGN.md`、Git 仓库位置）。
2. 向用户确认本次采用**模式 B（四窗口，默认）**还是**模式 A（Orca 单主控编排）**。
3. 如选模式 B：读取 [`references/roles/`](./references/roles/) 下的 4 份 Prompt，确保 `AGENTS.md` 已有「团队成员」表格框架，按窗口名称清晰展示 4 段可直接复制发送的提示词，并说明各窗口推荐选用的模型。
4. 如选模式 A：加载 [`references/orca-dispatch.md`](./references/orca-dispatch.md) 与 [`references/multi-model-rules.md`](./references/multi-model-rules.md)，直接以主控身份推进里程碑。
