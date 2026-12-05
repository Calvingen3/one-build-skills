# Orca 左侧栏可视化监工、Worktree 生命周期与跨 Session 通信指南

在 **Orca** 环境中，利用 `orca agent launch`、`orca worktree create`、`orca worktree rm --delete-branch` 和 `orca orchestration send` 构建**左侧栏即看板、合完即删尸**的研发流水线。

> 执行任何 Orca 命令前，先确认本会话对应的 CLI 名称（优先 `$ORCA_CLI_COMMAND`，否则 `orca`）。可用 `orca agent installed --json` 查看本机可用 Agent ID（常见为 `claude`、`codex`、`antigravity`）。

## 一、模式 B（默认）：3 常驻 Session + 左侧栏动态功能 Worktree

### 1. 启动 3 个常驻管理 Session（主工作区，绝不用隐藏子 Agent）
运行配套脚本（底层逐个调用 `orca agent launch`）：

```bash
python3 "<ob-team目录>/scripts/launch_team.py" --worktree current
```

- 在主工作区打开 3 个可见常驻标签页：**产品（`claude`）**、**测试（`codex`）**、**Git 管理（`codex`）**。
- 返回 JSON 中的 `result.launch.outcome.handle` 为通信地址（Chat 为 `orca_session_id:<id>`，Terminal 为终端 handle）。
- 随时查看所有存活 Session：`orca agent list --json`。
- 如需旧版固定 4 常驻窗口，传 `--with-static-dev`。

### 2. Git 管理动态拉起「功能分支 Worktree + 专属研发 Session」
每开工一个功能（先确认活跃功能 Worktree 数 **WIP ≤ 3**），Git 管理在 Orca 中执行：

```bash
orca worktree create \
  --environment local \
  --name "0.1.0-login" \
  --base-branch "release/0.1.0" \
  --branch "feature/0.1.0-login" \
  --parent-worktree active \
  --agent claude \
  --prompt "<研发角色提示词 + 本次SPEC路径与任务说明>" \
  --json
```

效果：
- Orca 左侧栏立即挂出一张可见的 `feature/0.1.0-login` 卡片；
- 同时在该功能分支目录内打开专属的 `claude` 研发 Session（物理隔离 `main`）；
- 从返回 JSON 中记录：
  - `result.worktree.id`（形如 `<repoId>::<worktreePath>`，后续清理必须用这个完整 ID）；
  - `result.worktree.path`（工作树绝对路径，供测试验收使用）；
  - `result.launch.outcome.handle`（该功能研发 Session 的通信地址，登记进 `AGENTS.md`「在飞功能分支」表）。

#### 特别注意：默认根仓 vs 可选商业分仓（嵌套 `src/.git`）的 Orca 侧栏边界
- **默认根仓统一 `.git`（推荐）**：项目根目录直接就是 Orca 的单一 Git 仓库，直接用 `--parent-worktree active` 创建功能分支即可，侧栏天然只有一个项目 + `main` + 在飞功能卡片，无任何多余条目。
- **可选商业分仓模式（根目录为 `folder`，子目录为 `src/.git`）**：
  - 必须先用 `orca repo add --path "<项目>/src" --kind git` 注册 `src/` 仓库，并用 `orca repo list --json` 拿到 `<repoId>`；
  - 建功能 Worktree 时显式传 `--repo "id:<repoId>"` 和 `--parent-worktree "id:<项目根目录worktreeId>"`（或 `folder:<folderId>`），让功能分支卡片挂载到主项目文件夹下方；
  - **已实测约束（切勿踩坑）**：登记 `src/` 后 Orca 左侧栏会同时多出一个顶层 `src` 项目（仅含 `main`）；**不要执行 `orca repo hide --repo id:<repoId>`** 试图藏掉它——Orca 隐藏底层 repo 会**连带把挂在父文件夹下的所有子功能分支卡片一并隐藏**。若希望侧栏绝对干净无多余 `src` 顶层项，新项目请直接采用默认根仓统一 `.git` 模式。

### 3. 合完即删尸（Zero-Zombie 清理命令）
功能分支通过测试并合入 `release/X.Y.Z` 后，Git 管理**立刻**执行安全清理（`--delete-branch` 自带安全校验，仅删除已证明合并的本地分支，绝不误删未合代码）：

```bash
orca worktree rm \
  --environment local \
  --worktree "id:<result.worktree.id>" \
  --delete-branch \
  --json
```

> 注意：`orca worktree rm` 拒绝 `--worktree current` / `active`，必须传入 `orca worktree list --json` 中的完整 `id:<repoId>::<path>`！

每次合并清理完毕后，Git 管理必须跑一次巡检并汇报存活数：
```bash
orca worktree list --json
git branch
```

### 4. 跨 Session 点对点发消息（无须 Task / Run）
把交接正文先写成临时文件（禁止使用 heredoc `<<`），再用 `orca orchestration send` 直接发给 `AGENTS.md` 中登记的对方 Handle：

```bash
orca orchestration send \
  --to "<对方 orca_session_id:... 或 terminal handle>" \
  --type dispatch \
  --subject "<简短主题>" \
  --body-file "<消息文件路径>" \
  --json
```

常用 `--type`：
- `dispatch`：派发任务（产品交 SPEC 给 Git 管理开工、研发交测、测试打回研发）
- `question`：提问并期待对方用 `orca orchestration reply --id <msg_id> --body-file <file> --json` 回复
- `merge_ready`：测试通过，通知 Git 管理将功能分支合入版本分支并删尸
- `handoff`：完整移交所有权
- 省略 `--type`（默认 `status`）：进度汇报（Git 管理通知产品某功能已合入并清理）

> 严禁用 `terminal send` 往别人终端硬敲字，也严禁在模式 B 下用 `invoke_subagent` 代替给对应岗位 Session 发消息。

### 5. 按需呼叫临时外援（Gemini 顾问 / Codex 成块后端）与浏览器验收
- **产品 Session（Claude）呼叫 Gemini（`antigravity`）只读顾问**（大方案独立双轨盲评 / 原型与界面文案润色）：
  - 只传用户原话与 `docs/facts/` 事实（不传主控草稿），要求**只读不改文件**、不确定处标「推测」；
  - 若需要结果自动回流当前会话，使用：
    ```bash
    orca orchestration worker-start --environment local --worktree current --agent antigravity --spec-file <advisor-prompt.md>
    ```
  - 发起后结束本轮，等待 Orca 收到 `worker_done` 后自动唤醒，绝不轮询。
- **功能研发 Session（Claude）派成块后端/算法给 Codex**：
  - 仅在满足派活阈值（接口和验收标准定死、与页面弱耦合的后端/算法/数据处理/硬 Bug）时，在**当前功能分支工作树内**派给 Codex 专项协助，收回后由功能研发读 Diff、跑测试并完成「改全与核实」。
- **测试 Session（Codex）做真实页面点击验收**：
  - 优先使用 **Orca 内置浏览器**（`orca-cli` 浏览器命令）打开本地预览地址实测点击、切移动端与深浅色、保留失败证据。

---

## 二、模式 A（可选）：Orca 单主控编排模式

仅当用户**明确要求**只保留一个主控（产品）Session、由主控在后台动态派单子 Worker 时使用：
- 主控通过 `orca orchestration worker-start --environment local --agent <claude|codex|antigravity> --worktree new-child --name <short-name> --spec-file <file>` 按需启动开发、审查/测试与 Git 管理 Worker（并发不超过 3 个），发出后结束回合等待唤醒；
- 严守**开发与测试独立**、**合完即删尸**与**4 个核心人工门禁**。

## 三、Orca 操作避坑纪律

- 多行正文一律先写文件，通过 `--body-file` / `--spec-file` 传递，不用 heredoc（`<<`）。
- 绝不写死循环或 `sleep` 轮询其他 Agent；发完消息或启动 Worker 后正常结束回合等待唤醒。
- 命令失败时读取具体报错字段，不盲目重开重复 Worktree/Session（丢回执时使用 `--retry-launch` / `--retry-request`）。
- 每次合并后及时清理临时消息文件、残留测试进程与已合并 Worktree。
