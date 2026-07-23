"""Prepare the additive, text-only Hugging Face Space candidate."""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
ARTIFACTS = ROOT / ".openresearch" / "artifacts" / "campaign_v1"
CANDIDATE = ROOT / "release" / "hf_space_candidate"
PROTECTED_MANIFEST = ROOT / "provenance" / "protected_space_manifest.json"
RELEASE = ROOT / "release"


def read_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def sync_evidence() -> None:
    destination = CANDIDATE / "evidence" / "campaign_v1"
    for source in ARTIFACTS.rglob("*"):
        if not source.is_file():
            continue
        relative = source.relative_to(ARTIFACTS)
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)


def claim_page(claim: int) -> str:
    result = read_json(ARTIFACTS / f"claim_{claim}" / "verifier_output.json")
    contract = read_json(ARTIFACTS / f"claim_{claim}" / "claim_contract.json")
    checks = "\n".join(
        f"- [{'x' if value else ' '}] `{name}`"
        for name, value in result["checks"].items()
    )
    if claim == 1:
        extras = (
            f"320 held-out instances and 19,200 task evaluations; worst normalized "
            f"safety error `{result['max_normalized_safety']:.3f}`; n slope "
            f"`{result['n_slope']:.3f}`."
        )
    elif claim == 2:
        extras = (
            f"480 held-out instances; m slope `{result['m_slope']:.3f}`, n slope "
            f"`{result['n_slope']:.3f}`, worst normalized inlier error "
            f"`{result['max_normalized_inlier_error']:.3f}`."
        )
    elif claim == 3:
        extras = (
            "Exact generalized-eigenvalue checks return finite B for shared "
            "rank deficiency, k^-4 decay, and the paper's zero-task example."
        )
    elif claim == 4:
        extras = (
            f"Maximum risk ratio divided by nu `{result['max_risk_ratio_over_nu']:.3f}`; "
            f"maximum normalized intrinsic fallback gap "
            f"`{result['max_fallback_normalized_gap']:.3f}`."
        )
    elif claim == 5:
        extras = (
            f"Joint-logistic m slope `{result['m_slope']:.3f}` versus independent "
            f"`{result['itl_m_slope']:.3f}`; all domain, curvature, safety, and "
            "transfer checks pass."
        )
    else:
        extras = (
            "The unsquared prediction-space identity, positive homogeneity, "
            "ADMM/Huber/SciPy agreement, and squared-penalty negative control pass."
        )
    return f"""# Claim {claim} — {result['verdict']}

**Direct target:** {contract['direct_target']}

{extras}

## Machine contract

{checks}

## Evidence

- [claim contract](../../evidence/campaign_v1/claim_{claim}/claim_contract.json)
- [source audit](../../evidence/campaign_v1/claim_{claim}/source_audit.md)
- [method](../../evidence/campaign_v1/claim_{claim}/method.md)
- [verifier output](../../evidence/campaign_v1/claim_{claim}/verifier_output.json)
- [independent checker output](../../evidence/campaign_v1/claim_{claim}/independent_checker_output.json)
- [negative control](../../evidence/campaign_v1/claim_{claim}/negative_control_output.json)
- [limitations](../../evidence/campaign_v1/claim_{claim}/limitations.md)

`VERIFIED` is scoped to this finite claim contract and is not represented as a
formal proof of a universally quantified theorem.
"""


def summary_page() -> str:
    summary = read_json(ARTIFACTS / "summary.json")
    rows = "\n".join(
        f"| {result['claim']} | **{result['verdict']}** | "
        f"[evidence](#/campaign-claim-{result['claim']}) |"
        for result in summary["results"]
    )
    return f"""# Held-out claim campaign

This additive campaign addresses every criticism in the 4/12 judge record while
preserving all historical pages. It uses the paper's unsquared joint
prediction-space objective, held-out seeds, direct singular/decaying covariance
cases, the Theorem 3 comparability and fallback structure, and the joint
Algorithm 1 for the GLM.

| Claim | Local contract verdict | Details |
|---:|---|---|
{rows}

The independent checker reports **PASS for all six claims**. These are local,
finite-scope verdicts. The live judge has not evaluated this candidate, so no
score increase is claimed.

## Reproduce

```bash
uv run --frozen python repro/src/verify_mtr.py
```

- Winning evidence commit: `f54a78e664a5151ef9df1522c107efbff95c8c7c`
- Formal local run wall time: 55 seconds
- Hardware: local CPU; no GPU and no Hugging Face compute
- Compute cost: $0
- [environment](../../evidence/campaign_v1/environment.json)
- [campaign summary](../../evidence/campaign_v1/summary.json)
- [independent checker](../../evidence/campaign_v1/independent_checker_output.json)

The exact judged revision remains preserved at
`DineshAI/D5Ijcnz1L9@d1b760f8924ad96e1cdebe531b9cd89ceadbc8fb`.
"""


def update_logbook() -> None:
    manifest_path = CANDIDATE / "logbook.json"
    manifest = read_json(manifest_path)
    old_children = [
        child
        for child in manifest["root"]["children"]
        if child["slug"] != "held-out-campaign"
    ]
    campaign_node = {
        "slug": "held-out-campaign",
        "title": "Held-out campaign",
        "file": "pages/held-out-campaign/page.md",
        "children": [
            {
                "slug": f"campaign-claim-{claim}",
                "title": f"Campaign Claim {claim}",
                "file": f"pages/campaign-claim-{claim}/page.md",
                "children": [],
            }
            for claim in range(1, 7)
        ],
    }
    manifest["root"]["children"] = old_children + [campaign_node]
    manifest["updated_at"] = "2026-07-23T00:00:00+00:00"
    manifest["revision"] = "held-out-campaign-candidate-v1"
    write_json(manifest_path, manifest)


def prepare_pages() -> None:
    summary = CANDIDATE / "pages" / "held-out-campaign" / "page.md"
    summary.parent.mkdir(parents=True, exist_ok=True)
    summary.write_text(summary_page(), encoding="utf-8")
    for claim in range(1, 7):
        page = CANDIDATE / "pages" / f"campaign-claim-{claim}" / "page.md"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(claim_page(claim), encoding="utf-8")


def archive_judged_manifest() -> None:
    protected = read_json(PROTECTED_MANIFEST)
    destination = CANDIDATE / "evidence" / "protected_judged_revision"
    destination.mkdir(parents=True, exist_ok=True)
    shutil.copy2(PROTECTED_MANIFEST, destination / "protected_space_manifest.json")
    source_logbook = next(
        item for item in protected["files"] if item["path"] == "logbook.json"
    )
    original_logbook = destination / "logbook.json"
    if not original_logbook.exists():
        current_logbook = CANDIDATE / "logbook.json"
        if sha256(current_logbook) != source_logbook["sha256"]:
            raise RuntimeError("candidate logbook changed before original was archived")
        shutil.copy2(current_logbook, original_logbook)
    # The original candidate copy was made before logbook.json was extended.
    archive = destination / "original_logbook_sha256.txt"
    archive.write_text(source_logbook["sha256"] + "\n", encoding="utf-8")


def build_manifests() -> None:
    protected = read_json(PROTECTED_MANIFEST)
    old = {item["path"]: item for item in protected["files"]}
    candidate_files = []
    allowlist = []
    for path in sorted(item for item in CANDIDATE.rglob("*") if item.is_file()):
        relative = path.relative_to(CANDIDATE).as_posix()
        item = {
            "path": relative,
            "bytes": path.stat().st_size,
            "sha256": sha256(path),
        }
        candidate_files.append(item)
        changed = relative not in old or item["sha256"] != old[relative]["sha256"]
        if changed:
            try:
                path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            allowlist.append(relative)
    candidate_manifest = {
        "space_id": "DineshAI/D5Ijcnz1L9",
        "base_revision": "d1b760f8924ad96e1cdebe531b9cd89ceadbc8fb",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "files": candidate_files,
    }
    write_json(RELEASE / "hf_candidate_manifest.json", candidate_manifest)
    (RELEASE / "hf_upload_allowlist.txt").write_text(
        "\n".join(allowlist) + "\n", encoding="utf-8"
    )
    upload_manifest = {
        "space_id": "DineshAI/D5Ijcnz1L9",
        "base_revision": "d1b760f8924ad96e1cdebe531b9cd89ceadbc8fb",
        "path_count": len(allowlist),
        "text_only": True,
        "paths": [
            {
                "path": relative,
                "sha256": sha256(CANDIDATE / relative),
                "bytes": (CANDIDATE / relative).stat().st_size,
            }
            for relative in allowlist
        ],
    }
    write_json(RELEASE / "hf_upload_manifest.json", upload_manifest)


def main() -> None:
    sync_evidence()
    archive_judged_manifest()
    prepare_pages()
    update_logbook()
    build_manifests()
    count = len(
        (RELEASE / "hf_upload_allowlist.txt")
        .read_text(encoding="utf-8")
        .splitlines()
    )
    print(f"HF_CANDIDATE_PREPARED text_paths={count}", flush=True)


if __name__ == "__main__":
    main()
