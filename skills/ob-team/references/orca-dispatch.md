# Orca 独立 Session 启动、跨 Session 通信与模式 A/B 指南

在 **Orca** 环境中，优先使用 Orca 原生的**独立可见 Session（`orca agent launch`）**与**跨 Session 邮件（`orca orchestration send`）**，替代手工胶水脚本或隐藏子 Agent。

> 执行任何 Orca 命令前，先确认本会话对应的 CLI 名称（优先 `$ORCA_CLI_COMMAND`，否则 `orca`）。可用 `orca agent installed --json` 查看本机可用 Agent ID（常见为 `claude`、`codex`、`antigravity`）。

## 一、模式 B（默认）：4 个独立可见 Session 的启动与通信

### 1. 拉起 4 个可见 Session（绝不用隐藏子 Agent）
使用配套脚本（底层逐个调用 `orca agent launch`）：

```bash
python3 "<ob-team目录>/scripts/launch_team.py" --worktree current
```

等价的底层 Orca 原生命令示例：
```bash
orca agent launch --environment local --agent claude --worktree current --prompt "<产品提示词>" --json
orca agent launch --environment local --agent claude --worktree current --prompt "<研发提示词>" --json
orca agent launch --environment local --agent codex  --worktree current --prompt "<测试提示词>" --json
orca agent launch --environment local --agent codex  --worktree current --prompt "<Git管理提示词>" --json
```

- 每个命令都会在 Orca 界面打开一个**真实可见的独立 Session 标签页**（按你的 Orca 设置为 Chat 或 Terminal），**不是**后台隐藏子 Agent。
- 返回 JSON 中的 `result.launch.outcome.handle` 即为该 Session 的通信地址（Chat 为 `orca_session_id:<id>`，Terminal 为终端 handle）。
- 随时查看全部活着的 Session 及其 ID：
  ```bash
  orca agent list --json
  ```

### 2. 四个 Session 之间如何点对点交接（无须 Task / Run）
把交接正文先写成临时文件（禁止使用 heredoc `<<`），再用 `orca orchestration send` 直接发给 `AGENTS.md` 中登记的对方 Handle：

```bash
orca orchestration send \
  --to "<对方 orca_session_id:... 或 terminal handle>" \
  --type dispatch \
  --subject "<简短主题>" \
  --body-file "<消息文件路径>" \
  --json
```

常用 `--type` 取值：
- `dispatch`：派发任务（如产品交 SPEC 给研发、研发交测、测试打回研发）
- `question`：向对方提问并期待回复（对方用 `orca orchestration reply --id <msg_id> --body-file <file> --json` 回复）
- `merge_ready`：测试通过，通知 Git 管理将功能分支合入版本分支
- `handoff`：完整移交所有权
- 省略 `--type`（默认 `status`）：进度通知（如 Git 管理通知产品某功能已合入版本分支）

> 注意：永远使用 `orca orchestration send` 跨 Session 发消息，**不要**用 `terminal send` 往别人终端硬敲字，也不要在模式 B 下用 `invoke_subagent` 代替发消息给对应岗位 Session。

### 3. 在模式 B 中按需呼叫临时外援（Gemini 顾问 / Codex 成块后端）
以下两种临时专项协助，既可以开可见独立 Session，也可以按需发一次性受管任务：
- **产品 Session（Claude）呼叫 Gemini（`antigravity`）只读顾问**（大方案独立双轨盲评 / 原型与界面文案润色）：
  - 只传用户原话与 `docs/facts/` 事实（不传主控草稿），明确要求**只读不改文件**、不确定处标「推测」；
  - 若需要结果自动回流当前会话，使用：
    ```bash
    orca orchestration worker-start --environment local --worktree current --agent antigravity --spec-file <advisor-prompt.md>
    ```
  - 发起后结束本轮，等待 Orca 收到 `worker_done` 后自动唤醒，绝不轮询。
- **研发 Session（Claude）派成块后端/算法给 Codex**：
  - 仅在满足派活阈值（接口和验收标准定死、与页面弱耦合的后端/算法/数据处理/硬 Bug）时派发，在 Git 管理建好的功能工作树内执行；收回后由研发 Session 读 Diff、跑测试并完成「改全与核实」。
- **测试 Session（Codex）做真实页面点击验收**：
  - 优先使用 **Orca 内置浏览器**（`orca-cli` 浏览器命令）打开本地预览地址实测点击、切移动端与深浅色、保留失败证据。

---

## 二、模式 A（可选）：Orca 单主控编排模式

仅当用户**明确要求**只保留一个主控（产品）Session、由主控在后台动态派单子 Worker 时使用：

1. 用户只与主控（推荐 `claude`）对话，确认里程碑、原型、SPEC。
2. 签发 SPEC 后，主控使用 `orca orchestration worker-start --environment local --agent <claude|codex|antigravity> --worktree new-child --name <short-name> --spec-file <file>` 按需启动开发、审查/测试与 Git 管理 Worker（并发建议不超过 4 个），发出后结束当前回合等待 Orca 唤醒。
3. 严守**开发与测试独立**（绝不复用开发 Worker 做验收）以及**4 个核心人工门禁**（整版串测通过后必须停下等用户亲自验收并说出「验收通过」，再合入 `main`）。

## 三、Orca 操作避坑纪律

- 多行正文一律先写文件，通过 `--body-file` / `--spec-file` 传递，不用 heredoc（`<<`）。
- 绝不写死循环或 `sleep` 轮询其他 Agent；发完消息或启动 Worker 后正常结束回合等待唤醒。
- 命令失败时读取具体报错字段，不盲目重开重复 Session（`agent launch` 丢回执时使用 `--retry-launch <operationId>`）。
- 任务合并并验收后，及时清理临时消息文件、残留测试进程与已完成的功能工作树。
