#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SKILLS_SRC="${REPO_ROOT}/skills"

TARGETS=(
  "${HOME}/.agents/skills"
  "${HOME}/.claude/skills"
  "${HOME}/.codex/skills"
)

MODE="install"
if [[ "${1:-}" == "--uninstall" ]]; then
  MODE="uninstall"
elif [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  echo "Usage: $(basename "$0") [--uninstall]"
  echo "Symlinks all skills/ob-* into ~/.agents/skills, ~/.claude/skills, and ~/.codex/skills."
  exit 0
fi

if [[ ! -d "${SKILLS_SRC}" ]]; then
  echo "Error: skills directory not found at ${SKILLS_SRC}" >&2
  exit 1
fi

for target_dir in "${TARGETS[@]}"; do
  if [[ "${MODE}" == "install" ]]; then
    mkdir -p "${target_dir}"
  fi

  for skill_path in "${SKILLS_SRC}"/ob-*; do
    [[ -d "${skill_path}" ]] || continue
    skill_name="$(basename "${skill_path}")"
    link_path="${target_dir}/${skill_name}"

    if [[ "${MODE}" == "uninstall" ]]; then
      if [[ -L "${link_path}" ]]; then
        current_target="$(readlink "${link_path}")"
        if [[ "${current_target}" == "${skill_path}" ]]; then
          rm "${link_path}"
          echo "Removed: ${link_path}"
        else
          echo "Skipped (points elsewhere): ${link_path} -> ${current_target}"
        fi
      fi
    else
      if [[ -L "${link_path}" ]]; then
        rm "${link_path}"
      elif [[ -e "${link_path}" ]]; then
        echo "Warning: ${link_path} exists and is not a symlink; skipping to avoid overwriting." >&2
        continue
      fi
      ln -s "${skill_path}" "${link_path}"
      echo "Linked: ${link_path} -> ${skill_path}"
    fi
  done
done

echo "Done (${MODE})."
