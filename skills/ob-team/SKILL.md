---
name: ob-team
description: Assemble and run the ONE BUILD 4-role multi-model product & engineering team (Product, Dev, QA/Review, Git Manager) using Orca visual sidebar supervision (3 persistent sessions + dynamic feature-branch Dev worktrees, Mode B default) or Orca orchestrated workers (Mode A optional) across Claude, Gemini, and Codex. Use when entering implementation and delivery for a milestone.
---

# 四角色多模型产研团队（ob-team）

在同一个项目下组建 **产品 / 研发 / 测试 / Git 管理** 四角色团队，按各模型最强特长分工，并利用 **Orca 左侧栏可视化监工 + 零僵尸 Git 硬纪律**，彻底根治多分支失控、僵尸工作树和主线长期不合并的问题。

> **核心硬约束（必读）**：
> - 默认模式（**模式 B：Orca 左侧栏可视化监工**）= 主工作区常驻 **3 个可见 Session（产品 / 测试 / Git 管理）** + 每个功能由 Git 管理通过 `orca worktree create --agent claude` **直接在独立功能分支的工作树里动态拉起研发 Session**。
> - **绝对禁止**用隐藏子 Agent（如 `invoke_subagent` / `Agent` 工具）或 `orca orchestration worker-start` 替代常驻管理 Session 或功能分支工作树！
> - **唯一建枝权 & 零僵尸纪律**：全队只有 **Git 管理** 有权建枝/建 worktree/合并/删尸；并发功能分支上限 **WIP ≤ 3**；功能合入 `release/X.Y.Z` 立刻 `orca worktree rm --delete-branch` 清卡片删分支，整版验收合入 `main` 后立刻清 `release/*`，左侧栏回归干净的 `main`。

## 参考资料索引（按需加载）

- **一键拉起常驻可见 Session 脚本**：[`scripts/launch_team.py`](./scripts/launch_team.py)
- **多模型性格分工、双轨方案、文案顾问、派活阈值、分级审查与硬检查规则**：[`references/multi-model-rules.md`](./references/multi-model-rules.md)
- **Orca 左侧栏 Worktree 创建/清理、跨 Session 发消息与模式 A/B 指南**：[`references/orca-dispatch.md`](./references/orca-dispatch.md)
- **四角色完整提示词模板**：
  - 产品 Agent（默认 `claude` + 按需 `antigravity`/Gemini 只读顾问）：[`references/roles/product.md`](./references/roles/product.md)
  - 研发 Agent（默认 `claude` 按功能运行在专属功能分支 Worktree；重后端按阈值派 `codex`）：[`references/roles/dev.md`](./references/roles/dev.md)
  - 测试 Agent（默认 `codex` 分级审查与实测 + 必要时 `claude` 复核视觉）：[`references/roles/qa.md`](./references/roles/qa.md)
  - Git 管理 Agent（默认 `codex` 唯一建枝权、WIP≤3、合完即删尸、版本记录）：[`references/roles/git.md`](./references/roles/git.md)

## 启动前检查

建团队前，先核对项目根目录前置条件（缺项时清晰告知用户，由用户决定是否先补齐）：

1. **产品事实与里程碑**：`docs/facts/` 与 `docs/spec/milestones.md`（若项目沿用 `docs/Spec/` 则尊重已有目录）。
2. **视觉风格文档**：有界面项目需已具备 `DESIGN.md`（可由 `/ob-ui` 生成）。
3. **项目目录与 Git 仓库**：确认 Git 仓库位置（默认根目录 `.git`，或可选商业分仓模式 `src/.git`）；尚未初始化 Git 没关系，Git 管理 Session 会负责初始化（默认在根目录初始化）。
4. **产品 Agent 推荐配套 Skill**：
   - `open-artifact`（`design` 类型，原 `baoyu-design`）：画原型图（来源：`github.com/JimLiu/open-artifact`）
   - `to-spec`：沉淀标准 SPEC（来源：`github.com/mattpocock/skills`）

## 两种运行模式

### 模式 B：Orca 左侧栏可视化监工模式（默认推荐）

#### 在 Orca 环境中（3 常驻管理 Session + 动态功能分支研发）

1. 检查 Orca CLI 与本机已安装 Agent（`orca agent installed --json`），默认映射为：
   - **主工作区常驻 3 个可见 Session**：
     - **产品** → `claude`
     - **测试** → `codex`
     - **Git 管理** → `codex`
   - **研发** → 不常驻在 `main` 上，而是每开工一个功能时由 **Git 管理** 通过 `orca worktree create --branch feature/... --base-branch release/... --parent-worktree active --agent claude` **直接在功能分支工作树内动态拉起**（Orca 左侧栏同步长出该功能分支卡片，物理隔离 `main`，合并即连分支带卡片清空）。
2. 直接运行脚本在当前工作区拉起 **3 个常驻可见 Session**（切勿改用隐藏子 Agent）：
   ```bash
   python3 "<ob-team目录>/scripts/launch_team.py" --worktree current
   ```
   - 若用户希望**当前会话直接担任「产品」**、只新开「测试 + Git 管理」，加 `--skip-product`；
   - 若用户明确希望在主工作区也常驻一个静态研发窗口（旧版 4 常驻模式），加 `--with-static-dev`；
   - 如需调整某角色的 Agent，使用 `--product-agent` / `--dev-agent` / `--qa-agent` / `--git-agent`；
   - 如需显式指定工作区路径，传 `--worktree "path:$(pwd)"`。
3. 拿到脚本输出的 Session `handle` 后，立即更新项目根目录 `AGENTS.md` 中的**「团队成员」表格**，并建好**「在飞功能分支」表格**（供 Git 管理登记与清理每个活跃功能工作树）。
4. 向用户汇报已拉起的常驻 Session、模型、Handle 与 `AGENTS.md` 状态，提示用户切到「产品」Session 说：**「我们开始做第一个里程碑。」**

#### 在非 Orca 环境中（手动建 4 个会话）

1. 读取 `references/roles/` 下的 4 份提示词文件，按角色名称（`产品`、`研发`、`测试`、`Git 管理`）完整展示给用户；
2. 指导用户在客户端同一项目下新建 4 个会话并分别原样发送，全部登记到 `AGENTS.md` 后在「产品」会话启动。

### 模式 A：Orca 单主控编排模式（仅用户明确要求时切换）

仅当用户明确要求「不要开常驻窗口，只要你一个主控后台派 Worker 跑」时，再读取 [`references/orca-dispatch.md`](./references/orca-dispatch.md) 中的模式 A 章节执行。

## 你只需在 4 个节点出手

1. **定范围与版本**：和产品 Session 确认本次里程碑、版本号（如 `0.1.0`）和少量聚焦的功能点（小步快合主线）。
2. **审原型**：检查原型图，确认无多余按钮和解释性文案、核心功能摆在最显眼位置，改到满意为止。
3. **签发 SPEC**：看过 `docs/spec/` 下的需求规格说明书后，对产品 Session 说：**「说明书没问题，可以推进开发了。」**
4. **整版亲自验收**：收到产品 Session 通知后亲自点击走一遍产品；确认无误说出**「验收通过」**，版本分支才允许合入 `main` 并打标签。

## 一次完整的可视化监工闭环

1. **你 + 产品（Claude 常驻 Session）**：确定里程碑、版本号（如 `0.1.0`）与本版功能点（小步聚焦）。
2. **产品（Claude）+ 文案顾问（Antigravity/Gemini，可选）**：用 `open-artifact`（`design` 类型）画原型并精简文案，你检查并改到满意。
3. **产品（Claude）**：用 `to-spec` 写 SPEC 存入 `docs/spec/`，你说「说明书没问题，可以推进开发了」。
4. **产品 → Git 管理**：发送已签发 SPEC 与版本号，申请开工。
5. **Git 管理（Codex 常驻 Session）**：
   - 检查活跃功能工作树 **WIP ≤ 3**（满额则先催收口合并）；
   - 确保 `release/0.1.0` 已就绪；
   - 执行 `orca worktree create --name 0.1.0-<slug> --base-branch release/0.1.0 --branch feature/0.1.0-<slug> --parent-worktree active --agent claude --prompt "<研发提示词 + SPEC路径>" --json`；
   - **此时 Orca 左侧栏自动长出该功能分支卡片 + 专属研发 Session**；Git 管理将该分支、Worktree ID 与研发 Handle 登记进 `AGENTS.md`「在飞功能分支」表并通知产品。
6. **功能研发（该分支 Worktree 内的 Claude Session + 按需 Codex 后端）**：物理隔离在功能分支目录内按 SPEC 与 `DESIGN.md` 实现 → 走「改全与核实」自检 → 提交固定 commit 并发给测试。
7. **测试（Codex 常驻 Session + 必要时视觉复核）**：先对固定 commit 做**分级 Code Review（阻断 vs 建议，最多 2 轮熔断）**，再到该功能工作树实际运行点击验收；不通过打回该功能研发（修复并同提交固化硬检查）；通过后通知 Git 管理（`--type merge_ready`）。
8. **Git 管理合并并当场删尸**：将功能分支合入 `release/0.1.0` → 立刻执行 `orca worktree rm --worktree "id:<full-id>" --delete-branch --json`（**左侧栏该功能卡片消失、临时研发窗口关闭、已合分支删除**）→ 更新 `AGENTS.md`「在飞功能分支」表 → 核查并汇报当前存活分支数 → 通知产品核对版本进度。
9. **整版回归 → 人工验收 → 合入主分支并清版**：本版功能全部合入 `release/0.1.0` 后，测试在版本分支做整版串测 → 通知产品请你亲自验收 → 你说「验收通过」→ Git 管理合入 `main`、打标 `v0.1.0`、更新 `docs/版本记录.md`、**清理已合并的 `release/0.1.0` 分支与工作树**，左侧栏回归干净的 `main`。

> 第 5–8 步并行推进时（最多 3 个功能在飞），你可以一眼通过 Orca 左侧栏监工，同时在产品 Session 设计下一个功能。
