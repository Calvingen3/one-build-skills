# ONE BUILD Skills (`ob-*`)

一套可组合、重工程纪律的 AI 研发全流程 Skill 套件：从项目建设、产品梳理、技术选型、UI 视觉规范、里程碑规划，一直到 **Claude / Gemini / Codex 多模型四角色团队交付**。

设计上借鉴模块化可组合思路（类似 `mattpocock/skills`）：
- 可以用一个总入口（`/ob-start`）从零走到上线；
- 可以单独调用任意一个阶段的 Skill（如 `/ob-init`、`/ob-ui`、`/ob-team`）；
- 中途接手项目或拿不准下一步时，随时用路由 Skill（`/ob-ask`）自动扫描项目状态并给出精准路线。

## 技能总览

### 入口与路由
| Skill | 用途 |
| :--- | :--- |
| **`ob-ask`** | 诊断当前项目现场（新项目或中途接手老项目），精准推荐下一步该调哪个 `ob-*` Skill |
| **`ob-start`** | 从 01 到交付的全流程总控，严格守住每个阶段的人工确认门禁，不抢跑 |

### 前期五步与视觉规范
| Skill | 阶段 | 核心产物 |
| :--- | :--- | :--- |
| **`ob-init`** | 01 项目建设 | `README.md`、`AGENTS.md`、`docs/facts/`、`docs/spec/`、`docs/工程规则.md`、根目录单一 Git 仓库（默认）或可选 `src/` 商业分仓 |
| **`ob-stories`** | 02 用户故事与优先级 | `docs/facts/user-stories.md`（稳定编号 `US-xxx` + P0–P2 分级） |
| **`ob-product`** | 03 产品功能与页面结构 | `docs/facts/product-functions.md`、`docs/facts/page-structure.md` |
| **`ob-tech`** | 04 技术方案与数据结构 | `docs/facts/technical-solution.md`、`docs/facts/database-schema.md`（大方案支持 Claude + Gemini 双轨盲评） |
| **`ob-ui`** | UI 选型与视觉规范 | `DESIGN.md`（内置 5 大类 24 个精选 UI 资源库按需加载） |
| **`ob-milestones`** | 05 开发里程碑 | `docs/spec/milestones.md`（`M1`/`M2` 目标、范围、依赖与可检查完成条件） |

### 多模型四角色交付
| Skill | 用途 |
| :--- | :--- |
| **`ob-team`** | 组建 **产品 / 研发 / 测试 / Git 管理** 四角色团队，默认采用 **Orca 左侧栏可视化监工模式**（3 常驻管理 Session + 动态功能分支研发 Worktree + 零僵尸 Git 纪律），同时兼容静态 4 窗口与模式 A 编排 |

## 核心设计特点

1. **单一事实来源（SSOT）**：所有经确认的产品与技术事实维护在 `docs/facts/`，文档间只用链接与稳定编号（`US-xxx`、`M1`）引用，绝不重复复制。
2. **四个人工关键门禁**：定里程碑与版本号 → 审原型 → 签发 SPEC → 整版亲自验收放行合入 `main`；合并与上线严格分离。
3. **Orca 左侧栏可视化监工 + 零僵尸 Git 纪律**：
   - 主工作区常驻 **产品（Claude）/ 测试（Codex）/ Git 管理（Codex）** 3 个可见 Session；
   - **唯一建枝权**归 Git 管理，**并发上限 WIP ≤ 3**；每开工一个功能由 Git 管理通过 `orca worktree create --agent claude` 在左侧栏长出可见的功能分支卡片并拉起专属研发 Session（物理隔离 `main`）；
   - 功能合入 `release/X.Y.Z` 立刻 `orca worktree rm --delete-branch` 删尸清卡片；整版验收合入 `main` 打标后立刻清 `release/*`，根治僵尸分支堆积与主线长期失步。
4. **发挥各模型最优特长**：
   - **Claude**：产品/总控主对接人、功能分支前端/视觉/联调研发、视觉还原复核；
   - **Gemini (Antigravity)**：只读军师（大方案双轨独立盲评）+ UI 文案与交互去冗余顾问；
   - **Codex (GPT)**：接口定死的独立后端/算法/硬 Bug 研发 + 分级代码审查（阻断 vs 建议，最多 2 轮熔断，高危文件 `xhigh`）+ 真实浏览器端到端验收 + 严谨 Git 守门人。
5. **防屎山硬约束**：内置「改全与核实」自检清单与「纠错固化成硬检查（Ratchet）」机制，把打回过的错误优先沉淀为类型检查、Lint 或守卫测试。

## 快速安装

### 一键软链安装（推荐：同步支持 Antigravity / Claude Code / Codex）

```bash
git clone https://github.com/Calvingen3/one-build-skills.git
cd one-build-skills
./scripts/install.sh
```

脚本会将 `skills/ob-*` 软链到以下目录（自动创建不存在的目录，重复运行安全幂等）：
- `~/.agents/skills/`（Antigravity / 通用 Agent）
- `~/.claude/skills/`（Claude Code）
- `~/.codex/skills/`（Codex）

如需卸载软链：

```bash
./scripts/install.sh --uninstall
```

### 配套推荐 Skill（产品 Agent）

- **`open-artifact`（`design` 类型，原 `baoyu-design`）**：画原型图（来源：[JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)）
- **`to-spec`**：沉淀标准 SPEC（来源：[mattpocock/skills](https://github.com/mattpocock/skills)）

## 使用方式

- **新项目从零开始**：直接调用 `/ob-start`（或按需从 `/ob-init` 一步步走）。
- **中途接手或不知道下一步干嘛**：直接调用 `/ob-ask`。
- **只想做 UI 风格定调**：直接调用 `/ob-ui`。
- **文档已齐，直接拉四角色团队开发**：直接调用 `/ob-team`。

## 目录结构

```text
.
├── README.md
├── scripts/
│   └── install.sh
└── skills/
    ├── ob-ask/SKILL.md
    ├── ob-start/SKILL.md
    ├── ob-init/SKILL.md
    ├── ob-stories/SKILL.md
    ├── ob-product/SKILL.md
    ├── ob-tech/SKILL.md
    ├── ob-milestones/SKILL.md
    ├── ob-ui/
    │   ├── SKILL.md
    │   └── references/ui-resources.md
    └── ob-team/
        ├── SKILL.md
        ├── scripts/
        │   └── launch_team.py
        └── references/
            ├── multi-model-rules.md
            ├── orca-dispatch.md
            └── roles/
                ├── product.md
                ├── dev.md
                ├── qa.md
                └── git.md
```
