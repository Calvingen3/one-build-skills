#!/usr/bin/env python3
"""Launch persistent visible Orca sessions for the ONE BUILD (ob-team) workflow.

Default (Orca Visual Supervision Mode):
  Launches 3 persistent management sessions on the main workspace:
    - product (claude)
    - qa (codex)
    - git (codex)
  Feature Dev sessions are launched dynamically by Git Manager inside each
  Orca-managed feature worktree via `orca worktree create --agent claude`,
  so the Orca sidebar becomes a live Kanban of active feature branches and
  Dev is physically isolated from `main`.

Legacy 4-static-session mode is still available via `--with-static-dev`.
Always uses `orca agent launch` (visible independent chat/terminal tabs),
never background subagents or `orchestration worker-start`.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

DEFAULT_ROLES = ("product", "qa", "git")
ALL_ROLES = ("product", "dev", "qa", "git")

ROLE_META = {
    "product": {
        "label": "产品",
        "default_agent": "claude",
        "owns": "里程碑/版本号确认、原型（open-artifact design）、SPEC（to-spec）、主对接与进度核对",
        "not_owns": "写代码、测试、操作 Git 分支",
    },
    "dev": {
        "label": "研发",
        "default_agent": "claude",
        "owns": "在专属功能分支工作树内按 SPEC 与 DESIGN.md 开发、改全自检、固化硬检查",
        "not_owns": "改需求、私自建分支/工作树、测试验收、合并分支",
    },
    "qa": {
        "label": "测试",
        "default_agent": "codex",
        "owns": "分级 Code Review（最多2轮熔断）、SPEC/视觉实测验收、整版回归",
        "not_owns": "改代码、改需求、操作 Git 分支",
    },
    "git": {
        "label": "Git 管理",
        "default_agent": "codex",
        "owns": "唯一建枝权、WIP<=3管控、orca worktree create拉起功能研发、合并即删尸、打标与版本记录",
        "not_owns": "写业务代码、测试、改需求、未经授权合入 main 或推送远端",
    },
}


def resolve_orca_bin() -> str:
    env_bin = os.environ.get("ORCA_CLI_COMMAND", "").strip()
    if env_bin:
        return env_bin
    found = shutil.which("orca")
    if found:
        return found
    mac_default = "/Applications/Orca.app/Contents/Resources/bin/orca"
    if os.path.isfile(mac_default):
        return mac_default
    raise SystemExit("Error: could not locate `orca` CLI (set ORCA_CLI_COMMAND or install Orca).")


def extract_role_prompt(role_file: Path) -> str:
    content = role_file.read_text(encoding="utf-8")
    m = re.search(r"```text\n(.*?)\n```", content, re.S)
    if not m:
        raise SystemExit(f"Error: no ```text``` prompt block found in {role_file}")
    return m.group(1).strip()


def get_installed_agents(orca_bin: str) -> list[str]:
    proc = subprocess.run(
        [orca_bin, "agent", "installed", "--json"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return []
    try:
        data = json.loads(proc.stdout)
        return [a["id"] for a in data.get("result", {}).get("agents", []) if "id" in a]
    except Exception:
        return []


def launch_session(
    orca_bin: str,
    agent: str,
    worktree: str,
    prompt: str,
    surface: str | None,
    dry_run: bool,
) -> dict:
    cmd = [
        orca_bin,
        "agent",
        "launch",
        "--environment",
        "local",
        "--agent",
        agent,
        "--worktree",
        worktree,
        "--prompt",
        prompt,
        "--json",
    ]
    if surface:
        cmd.extend(["--surface", surface])

    if dry_run:
        return {
            "ok": True,
            "dryRun": True,
            "agent": agent,
            "worktree": worktree,
            "surface": surface or "default",
            "promptChars": len(prompt),
            "commandPreview": [c if c != prompt else f"<prompt:{len(prompt)} chars>" for c in cmd],
        }

    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        return {
            "ok": False,
            "agent": agent,
            "returncode": proc.returncode,
            "stdout": proc.stdout.strip(),
            "stderr": proc.stderr.strip(),
        }
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return {
            "ok": False,
            "agent": agent,
            "error": "Non-JSON response from orca agent launch",
            "stdout": proc.stdout.strip(),
            "stderr": proc.stderr.strip(),
        }

    launch = data.get("result", {}).get("launch", {})
    outcome = launch.get("outcome", {})
    prompt_info = launch.get("prompt", {})
    handle = outcome.get("handle") or data.get("result", {}).get("agentTerminalHandle") or ""
    return {
        "ok": bool(data.get("ok", True)),
        "agent": agent,
        "kind": outcome.get("kind", "unknown"),
        "handle": handle,
        "promptOutcome": prompt_info.get("outcome", "unknown"),
        "raw": data,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Launch persistent visible Orca sessions for ONE BUILD (ob-team)."
    )
    parser.add_argument(
        "--worktree",
        default="current",
        help="Orca worktree selector (default: current; or path:/abs/path, id:..., folder:...).",
    )
    parser.add_argument("--product-agent", default=ROLE_META["product"]["default_agent"])
    parser.add_argument("--dev-agent", default=ROLE_META["dev"]["default_agent"])
    parser.add_argument("--qa-agent", default=ROLE_META["qa"]["default_agent"])
    parser.add_argument("--git-agent", default=ROLE_META["git"]["default_agent"])
    parser.add_argument(
        "--with-static-dev",
        action="store_true",
        help="Also launch a static Dev session on the main workspace (legacy 4-window mode).",
    )
    parser.add_argument(
        "--skip-product",
        action="store_true",
        help="Skip launching Product session (use when the current session is already Product).",
    )
    parser.add_argument(
        "--roles",
        default="",
        help="Comma-separated subset of roles to launch (product,dev,qa,git).",
    )
    parser.add_argument(
        "--surface",
        choices=["chat", "terminal"],
        default=None,
        help="Optional Orca launch surface override (chat or terminal).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate role prompts and print planned launch commands without opening sessions.",
    )
    args = parser.parse_args()

    orca_bin = resolve_orca_bin()
    installed = get_installed_agents(orca_bin)

    skill_dir = Path(__file__).resolve().parent.parent
    roles_dir = skill_dir / "references" / "roles"

    if args.roles.strip():
        selected_roles = [r.strip() for r in args.roles.split(",") if r.strip()]
        invalid = [r for r in selected_roles if r not in ROLE_META]
        if invalid:
            raise SystemExit(f"Error: unknown roles {invalid}. Valid: {', '.join(ALL_ROLES)}")
    else:
        base = ALL_ROLES if args.with_static_dev else DEFAULT_ROLES
        selected_roles = [r for r in base if not (args.skip_product and r == "product")]

    agent_by_role = {
        "product": args.product_agent,
        "dev": args.dev_agent,
        "qa": args.qa_agent,
        "git": args.git_agent,
    }

    if installed:
        for role in selected_roles:
            chosen = agent_by_role[role]
            if chosen not in installed:
                raise SystemExit(
                    f"Error: agent '{chosen}' for role '{role}' is not installed in Orca. "
                    f"Installed: {', '.join(installed)}"
                )

    results = []
    for role in selected_roles:
        role_file = roles_dir / f"{role}.md"
        prompt = extract_role_prompt(role_file)
        res = launch_session(
            orca_bin=orca_bin,
            agent=agent_by_role[role],
            worktree=args.worktree,
            prompt=prompt,
            surface=args.surface,
            dry_run=args.dry_run,
        )
        res["role"] = role
        res["roleLabel"] = ROLE_META[role]["label"]
        results.append(res)

    mode = "static-4-sessions" if "dev" in selected_roles else "orca-visual-3-plus-dynamic-dev"
    summary = {
        "mode": mode,
        "orcaBin": orca_bin,
        "installedAgents": installed,
        "worktree": args.worktree,
        "dryRun": args.dry_run,
        "sessions": results,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))

    if not args.dry_run:
        print("\n--- AGENTS.md 团队成员登记行参考 ---")
        print("| 角色 | 模型/Agent | 会话 ID / Handle | 负责什么 | 不负责什么 |")
        print("| :--- | :--- | :--- | :--- | :--- |")
        for r in results:
            meta = ROLE_META[r["role"]]
            handle = r.get("handle") or "（待通过 orca agent list --json 补充）"
            print(
                f"| {meta['label']} | {r['agent']} | `{handle}` | {meta['owns']} | {meta['not_owns']} |"
            )
        if "dev" not in selected_roles:
            meta = ROLE_META["dev"]
            print(
                f"| {meta['label']}（动态） | {args.dev_agent} | 由 Git 管理通过 `orca worktree create` 按功能拉起（见下方在飞功能分支表） | {meta['owns']} | {meta['not_owns']} |"
            )
            print("\n### 在飞功能分支（WIP 上限 3，由 Git 管理维护，合完即清）")
            print("| 版本/功能 | 分支名 | Worktree ID / 路径 | 研发 Handle | SPEC | 状态 |")
            print("| :--- | :--- | :--- | :--- | :--- | :--- |")

    failed = [r for r in results if not r.get("ok")]
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
