# Complete source — `repro/src/verify_mtr.py`

- SHA-256: `4eec850d6cf580e5829b13de9062c690f72999cdd83b7c5ec57fcaf01a66b31c`
- Bytes: `2309`
- [raw source](../../source/campaign_v2/repro/src/verify_mtr.py)

```python
"""Fail-closed entrypoint for the cumulative arXiv:2605.17126 campaign."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

import campaign


ROOT = Path(__file__).resolve().parents[2]
ARTIFACT_ROOT = ROOT / ".openresearch" / "artifacts" / "campaign_v2"


def main() -> int:
    summary = campaign.main()
    blocked = [
        result["claim"]
        for result in summary["results"]
        if result["verdict"] == "BLOCKED"
    ]
    print("CAMPAIGN_SUMMARY_BEGIN", flush=True)
    for result in summary["results"]:
        metrics = {
            key: value
            for key, value in result.items()
            if key not in {"checks", "cases"}
        }
        print(json.dumps(metrics, sort_keys=True), flush=True)
    print(
        json.dumps(
            {
                "verified_count": summary["verified_count"],
                "claim_count": len(summary["results"]),
                "blocked_claims": blocked,
                "runtime_s": summary["runtime_s"],
                "artifact_root": str(ARTIFACT_ROOT.relative_to(ROOT)),
            },
            sort_keys=True,
        ),
        flush=True,
    )
    print("CAMPAIGN_SUMMARY_END", flush=True)
    if blocked:
        print(
            f"FAIL_CLOSED blocked_claims={','.join(map(str, blocked))}",
            file=sys.stderr,
            flush=True,
        )
        return 1
    subprocess.run(
        [sys.executable, str(Path(__file__).with_name("independent_check.py"))],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(
        [sys.executable, str(Path(__file__).with_name("build_report.py"))],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(
        [
            sys.executable,
            "-m",
            "marimo",
            "check",
            str(ROOT / "notebooks" / "multitask_regression_reproduction.py"),
        ],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(
        [sys.executable, str(Path(__file__).with_name("prepare_release.py"))],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(
        [sys.executable, str(Path(__file__).with_name("release_gate.py"))],
        cwd=ROOT,
        check=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```
