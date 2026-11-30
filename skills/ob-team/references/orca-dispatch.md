# Orca 多 Agent 调度与双模式指南

当你运行在 **Orca** 环境中时，无需编写和维护手工胶水脚本（如自制 `agy-ask`、`codex-worker` 或 SSH 脚本），可以直接利用 Orca 原生的多 Agent 编排、Worktree 管理与内置浏览器能力。

> 执行任何 Orca 命令前，先确认本会话对应的 CLI 名称（优先使用环境变量 `$ORCA_CLI_COMMAND`，否则使用 `orca`），并遵循本机 Orca 版本的 `orchestration` 与 `orca-cli` Skill 指南（可通过 `orca skills get orchestration` / `orca skills get orca-cli` 查看最新参数）。

## 一、模式 B（四窗口可视化）下的 Orca 增效用法

即使保持 **产品 / 研发 / 测试 / Git 管理** 4 个常驻可视化窗口，仍可在关键节点用 Orca 顺手调用其他模型的专长：

### 1. 产品窗口（Claude）→ 拉起 Gemini 只读顾问
- **大方案独立双轨盲评**或**原型/页面文案与交互复审**时，在产品窗口发起一个只读 Worker（不新建 worktree，使用 `--worktree current`）：
  - 在任务说明中明确要求：**只读，不修改任何文件**；大方案只传用户原话与 `docs/facts/` 事实，不附主控草稿；不确定处标「推测」。
  - 示例结构（按本机 Orca 实际 agent id 替换 `<gemini-agent>`）：
    ```text
    orca orchestration worker-start --environment local --worktree current --agent <gemini-agent> --spec-file <prompt.md>
    ```
  - 发起后直接结束本轮，等待 Orca 收到 `worker_done` 后自动唤醒主控，无需轮询。

### 2. 研发窗口（Claude）→ 派发成块后端/算法给 Codex
- 遇到符合派活阈值（接口定死、与页面弱耦合的后端/算法/数据处理/硬 Bug）的子任务时，研发窗口可在 Git 管理建好的当前功能工作树中，将任务文件写入临时说明后派给 Codex Worker（或在需要隔离时建子工作树 `--worktree new-child`）：
  ```text
  orca orchestration worker-start --environment local --worktree current --agent codex --spec-file <backend-task.md>
  ```
- Codex 完成后，研发窗口读 Diff、跑自检测试、完成「改全与核实」后再提交并移交测试窗口。

### 3. 测试窗口（Codex）→ 使用 Orca 内置浏览器做真实点测
- 测试 Agent 严禁只看代码下结论。在 Orca 中优先使用 **Orca 内置浏览器**（`orca-cli` 浏览器命令）打开本地预览地址，按 SPEC 验收标准实际点击、验证移动端与深浅色、留存失败截图证据。

### 4. 四窗口之间的跨会话交接
- 若在 Orca 中使用独立常驻窗口，可通过 `AGENTS.md` 中的「团队成员」表记录各窗口的标识/会话 ID，并通过客户端或 Orca 的跨会话消息机制传递任务。
- 若使用 `orca orchestration send --to dispatch:<dispatch_id>`，支持对已启动的 Worker 持续追发后续任务。

---

## 二、模式 A（Orca 单主控编排，可选切换）

如果未来希望从「4 个常驻窗口」切换到「只开 1 个主控（产品）窗口，其余按需自动拉起」：

1. 你只与主控（推荐 **Claude**）对话，主控负责需求讨论、原型（`baoyu-design`）、SPEC（`to-spec`）以及整体进度协调。
2. 你签发 SPEC 后，主控按流程编排：
   - **分支与工作树**：通过独立 Git 管理 Worker（或严格遵循 `git.md` 规则）准备 `release/X.Y.Z` 与 `feature/...` 工作树（或由 `orca orchestration worker-start --worktree new-child --name <short-name>` 创建受管工作树）；
   - **并行开发**：多个互不冲突的功能可同时启动多个开发 Worker（建议同时不超过 4 个），各自在独立工作树工作；
   - **独立审查与测试**：开发 Worker 返回 `worker_done` 后，主控另起**独立的 Codex 测试/审查 Worker**（绝不复用开发 Worker 会话）对照 SPEC 审查与实测；
   - **回炉与合并**：不通过则向原开发 Worker 发回问题清单修复（最多 2 轮审查熔断）；通过后交 Git 管理合入版本分支；
   - **终审门禁不变**：整版串测通过后，主控必须停下来汇报功能列表与打开方式，**等你亲自验收并明确回复「验收通过」**，才交 Git 管理合并入 `main` 并打标签。

## 三、Orca 调度避坑纪律

- 多行任务描述先写成临时文件再用 `--spec-file` / `--body-file` 传入，不用 heredoc（`<<`），避免挂起终端。
- 发起 Worker 后直接结束当前回合等待 Orca 唤醒，绝不写死循环或 `sleep` 轮询状态。
- 失败时先读报错阶段与状态，不盲目重开重复 ID。
- 任务合并并验收后，及时清理不再需要的临时任务文件、测试进程与功能工作树。
