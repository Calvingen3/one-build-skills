---
name: ob-team
description: Assemble and run the ONE BUILD 4-role multi-model product & engineering team (Product, Dev, QA/Review, Git Manager) by launching 4 independent visible Orca sessions (Mode B default) or Orca orchestrated workers (Mode A optional) across Claude, Gemini, and Codex. Use when entering implementation and delivery for a milestone.
---

# 四角色多模型产研团队（ob-team）

在同一个项目下组建 **产品 / 研发 / 测试 / Git 管理** 四个独立可见的会话（Sessions），按各模型最强特长分工并跨会话接力。你只需要在 **4 个关键节点**出手，中间的原型、SPEC、开发、分级审查、测试、分支合并与版本记录由团队接力完成。

> **核心硬约束（必读）**：
> - 默认模式（**模式 B**）是拉起 **4 个独立可见的 Session 窗口/标签页**，让用户能直观看到谁在干活、干到哪里。
> - **绝对禁止**用隐藏子 Agent（如 `invoke_subagent` / `Agent` 工具）或 `orca orchestration worker-start` 替代这 4 个可见 Session！
> - 在 Orca 环境中，**必须**通过 [`scripts/launch_team.py`](./scripts/launch_team.py)（底层调用 `orca agent launch`）真正打开 4 个可见 Session，并把返回的真实 `orca_session_id` / terminal handle 写入 `AGENTS.md`（若用户明确说明「当前会话就是产品」，传 `--skip-product` 只另开其余 3 个 Session）。

## 参考资料索引（按需加载）

- **一键拉起 4 个可见 Orca Session 脚本**：[`scripts/launch_team.py`](./scripts/launch_team.py)
- **多模型性格分工、双轨方案、文案顾问、派活阈值、分级审查与硬检查规则**：[`references/multi-model-rules.md`](./references/multi-model-rules.md)
- **Orca 跨 Session 发消息与模式 A/B 操作指南**：[`references/orca-dispatch.md`](./references/orca-dispatch.md)
- **四角色完整提示词模板**：
  - 产品 Agent（默认 `claude` + 按需 `antigravity`/Gemini 只读顾问）：[`references/roles/product.md`](./references/roles/product.md)
  - 研发 Agent（默认 `claude` 前端/主研发 + 重后端按阈值派 `codex`）：[`references/roles/dev.md`](./references/roles/dev.md)
  - 测试 Agent（默认 `codex` 分级审查与实测 + 必要时 `claude` 复核视觉）：[`references/roles/qa.md`](./references/roles/qa.md)
  - Git 管理 Agent（默认 `codex` 严谨管分支、worktree 与版本记录）：[`references/roles/git.md`](./references/roles/git.md)

## 启动前检查

建团队前，先核对项目根目录前置条件（缺项时清晰告知用户，由用户决定是否先补齐）：

1. **产品事实与里程碑**：`docs/facts/` 与 `docs/spec/milestones.md`（若项目沿用 `docs/Spec/` 则尊重已有目录）。
2. **视觉风格文档**：有界面项目需已具备 `DESIGN.md`（可由 `/ob-ui` 生成）。
3. **项目目录**：上述文档均位于当前项目文件夹；尚未初始化 Git 没关系，Git 管理 Session 会负责初始化。
4. **产品 Agent 推荐配套 Skill**：
   - `open-artifact`（`design` 类型，原 `baoyu-design`）：画原型图（来源：`github.com/JimLiu/open-artifact`）
   - `to-spec`：沉淀标准 SPEC（来源：`github.com/mattpocock/skills`）

## 两种运行模式

### 模式 B：四独立可见 Session 模式（默认）

#### 在 Orca 环境中（自动拉起 4 个可见 Session）

1. 检查 Orca CLI 与本机已安装 Agent（`orca agent installed --json`），默认映射为：
   - **产品** → `claude`
   - **研发** → `claude`
   - **测试** → `codex`
   - **Git 管理** → `codex`
2. 直接运行脚本在当前工作区拉起 **4 个真实可见的独立 Session**（切勿改用隐藏子 Agent）：
   ```bash
   python3 "<ob-team目录>/scripts/launch_team.py" --worktree current
   ```
   - 如用户希望**当前会话直接担任「产品」**、只新开另外 3 个 Session，加上 `--skip-product`；
   - 如需调整某角色的 Agent，使用 `--product-agent` / `--dev-agent` / `--qa-agent` / `--git-agent`；
   - 如当前目录需要显式指定工作区路径，传 `--worktree "path:$(pwd)"`。
3. 拿到脚本输出的 4 个 Session `handle`（chat 为 `orca_session_id:...`，终端为 terminal handle）后，立即检查/更新项目根目录 `AGENTS.md` 中的「团队成员」表格，确保 4 个角色都登记了**真实的会话地址**（各新开 Session 启动后也会自核并回复「登记完了」）。
4. 向用户汇报 4 个已拉起的 Session、对应模型、Handle 与 `AGENTS.md` 状态，提示用户切到「产品」Session 说：**「我们开始做第一个里程碑。」**

#### 在非 Orca 环境中（手动建 4 个会话）

1. 读取 `references/roles/` 下的 4 份提示词文件，按角色名称（`产品`、`研发`、`测试`、`Git 管理`）完整展示给用户；
2. 指导用户在客户端同一项目下新建 4 个会话并分别原样发送；
3. 四个会话各自把会话 ID 登记到 `AGENTS.md` 并回复「登记完了」，即可在「产品」会话开始第一个里程碑。

### 模式 A：Orca 单主控编排模式（仅用户明确要求时切换）

仅当用户明确要求「不要开 4 个常驻窗口，只要你一个主控后台派 Worker 跑」时，再读取 [`references/orca-dispatch.md`](./references/orca-dispatch.md) 中的模式 A 章节按 `orca orchestration worker-start` 执行。

## 你只需在 4 个节点出手

1. **定范围与版本**：和产品 Session 确认本次里程碑、版本号（如 `0.1.0`）和功能点。
2. **审原型**：检查原型图，确认无多余按钮和解释性文案、核心功能摆在最显眼位置，改到满意为止。
3. **签发 SPEC**：看过 `docs/spec/` 下的需求规格说明书后，对产品 Session 说：**「说明书没问题，可以推进开发了。」**
4. **整版亲自验收**：收到产品 Session 通知后亲自点击走一遍产品；确认无误说出**「验收通过」**，版本分支才允许合入 `main` 并打标签。

## 一次完整的跨 Session 流转闭环

1. **你 + 产品（Claude Session）**：确定里程碑与版本号（如 `0.1.0`），梳理功能点。
2. **产品（Claude）+ 文案顾问（Antigravity/Gemini，可选）**：用 `open-artifact`（`design` 类型）画原型并精简文案，你检查并改到满意。
3. **产品（Claude）**：用 `to-spec` 写 SPEC 存入 `docs/spec/`，你说「说明书没问题，可以推进开发了」。
4. **产品 → 研发**（`orca orchestration send --to <研发handle> --type dispatch`）：交出 SPEC。
5. **研发 → Git 管理**：申请从版本分支（`release/0.1.0`）拉出功能分支（如 `feature/0.1.0-login`）与独立工作树；Git 管理建好后发回工作树路径。
6. **研发（Claude Session + 按需 Codex 后端）**：在工作树中按 SPEC 与 `DESIGN.md` 实现 → 走「改全与核实」自检 → 提交并交测试。
7. **测试（Codex Session + 必要时视觉复核）**：先过**分级 Code Review（阻断 vs 建议，最多 2 轮熔断）**，再按 SPEC 与 `DESIGN.md` 实际运行点击验收；不通过打回研发（修复并在同提交固化硬检查）；通过后通知 Git 管理。
8. **Git 管理 → 产品**：将功能分支合并进版本分支、清理对应工作树，通知产品核对版本进度。
9. **整版回归 → 人工验收 → 合入主分支**：本版本功能全部合并后，测试在版本分支做整版串测 → 通知产品请你亲自验收 → 你说「验收通过」→ Git 管理合入 `main`、打标 `v0.1.0` 并更新 `docs/版本记录.md`。

> 第 4–8 步并行推进时，你可以继续在产品 Session 设计下一个功能。
