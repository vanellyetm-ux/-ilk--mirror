"""Deterministic, read-only daily continuity report for the MOSAIC staging branch."""
from datetime import datetime, timezone
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
BRANCH = "feature/mosaic-olpirt-foundation-20261215"
REQUIRED = [
    "docs/CONTINUOUS-EVOLUTION-CHARTER.md",
    "docs/MOSAIC-EQUILIBRIUM-SPEC.md",
    "docs/PONS-SENTINEL.md",
    "docs/AERIS-NETWORK-BOUNDARY.md",
    "docs/REPOSITORY-MIGRATION-MANIFEST.md",
    "schemas/motion-dna.schema.json",
    "tools/mosaic_guard.py",
    "tests/test_mosaic_guard.py",
]

def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()

def main() -> int:
    missing = [p for p in REQUIRED if not (ROOT / p).is_file()]
    branch = git("branch", "--show-current")
    commit = git("rev-parse", "HEAD")
    changes = git("status", "--short")
    lines = [
        "# MOSAIC Daily Continuity Report",
        "",
        f"- Generated: {datetime.now(timezone.utc).isoformat()}",
        f"- Branch: {branch}",
        f"- Commit: {commit}",
        f"- Expected branch: {BRANCH}",
        f"- Required files missing: {len(missing)}",
        f"- Working tree status: {'clean' if not changes else 'has local changes'}",
        "",
        "## Required files",
    ]
    lines.extend(f"- {'MISSING' if p in missing else 'PRESENT'}: {p}" for p in REQUIRED)
    lines += [
        "",
        "## Protected invariants",
        "- SQEIB: immutable; canonical source and byte baseline still require discovery.",
        "- Original branches: preserve; no merge or force-push by this workflow.",
        "- PONS: dormant; policy gate only, no network/device actuation.",
        "- Production: no deployment or automatic source mutation.",
        "",
        "## Outstanding work",
        "See docs/CONTINUOUS-EVOLUTION-CHARTER.md. Unknown items remain unresolved.",
        "",
        "## Next step",
        "Audit one repository at a time, preserve evidence, and propose a scoped adapter with independent tests.",
    ]
    report = "\n".join(lines) + "\n"
    print(report)
    Path("continuity-report.md").write_text(report, encoding="utf-8")
    return 1 if missing or branch != BRANCH else 0

if __name__ == "__main__":
    raise SystemExit(main())
