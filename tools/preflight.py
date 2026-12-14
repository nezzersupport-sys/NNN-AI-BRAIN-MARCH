#!/usr/bin/env python3
"""Safe CPU-only preflight checks for the public NNN runner."""

from pathlib import Path
import sys


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    required = [
        root / "README.md",
        root / "runner" / "README.md",
    ]
    missing = [str(path.relative_to(root)) for path in required if not path.is_file()]
    if missing:
        print("Missing required files:")
        for item in missing:
            print(f"- {item}")
        return 1

    workflow_dir = root / ".github" / "workflows"
    workflows = list(workflow_dir.glob("*.yml")) + list(workflow_dir.glob("*.yaml"))
    if not workflows:
        print("No workflow definitions found.")
        return 1

    print("NNN public runner preflight: PASS")
    print(f"Workflow definitions found: {len(workflows)}")
    print("Execution class: CPU-only; no GPU generation is performed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
