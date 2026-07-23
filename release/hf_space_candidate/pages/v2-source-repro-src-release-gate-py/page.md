# Complete source — `repro/src/release_gate.py`

- SHA-256: `85569355127b07f9eed5c0ae7e25579ef0378915bdf83112a2b4ea27a690630c`
- Bytes: `14206`
- [raw source](../../source/campaign_v2/repro/src/release_gate.py)

```python
"""Fail-closed validation of report, evidence, and additive Space candidate."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import re
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
ARTIFACTS = ROOT / ".openresearch" / "artifacts" / "campaign_v2"
CANDIDATE = ROOT / "release" / "hf_space_candidate"
RELEASE = ROOT / "release"
PROTECTED_MANIFEST = ROOT / "provenance" / "protected_space_manifest.json"
PUBLISHED_MANIFEST = RELEASE / "published_space_841c71_manifest.json"
FORMAL_HF_RECEIPT = ROOT / "provenance" / "formal_hf_run_v2.json"
FIXED_COMMAND = "uv run --frozen python repro/src/verify_mtr.py"
BASE_REVISION = "841c71e9cae14bcef83c6ec1451e1e5f95443796"
SOURCE_FILES = (
    "repro/src/mtr.py",
    "repro/src/campaign.py",
    "repro/src/independent_check.py",
    "repro/src/build_report.py",
    "repro/src/prepare_release.py",
    "repro/src/release_gate.py",
    "repro/src/verify_mtr.py",
    "pyproject.toml",
    "uv.lock",
    ".python-version",
    "provenance/formal_hf_run_v2.json",
)


def read_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def flatten(node: dict[str, Any]) -> list[dict[str, Any]]:
    return [node] + [
        descendant
        for child in node.get("children", [])
        for descendant in flatten(child)
    ]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    checks: dict[str, bool] = {}

    def require(name: str, condition: bool) -> None:
        checks[name] = bool(condition)
        if not condition:
            raise AssertionError(name)

    try:
        summary = read_json(ARTIFACTS / "summary.json")
        independent = read_json(ARTIFACTS / "independent_checker_output.json")
        require(
            "six_terminal_verified_claims",
            len(summary["results"]) == 6
            and all(result["verdict"] == "VERIFIED" for result in summary["results"]),
        )
        require("independent_checker_passed", independent["all_passed"] is True)
        formal_run = read_json(FORMAL_HF_RECEIPT)
        require(
            "formal_hf_cpu_upgrade_run_done",
            formal_run["backend"] == "hf"
            and formal_run["flavor"] == "cpu-upgrade"
            and formal_run["status"] == "done"
            and formal_run["independent_checker_passed"] is True
            and formal_run["publication_performed"] is False,
        )
        require(
            "formal_hf_run_fixed_command",
            formal_run["fixed_command"] == FIXED_COMMAND,
        )
        require(
            "formal_hf_run_all_six_verified",
            len(formal_run["claim_results"]) == 6
            and all(
                result["verdict"] == "VERIFIED"
                for result in formal_run["claim_results"]
            ),
        )
        receipt_copy = (
            CANDIDATE
            / "evidence"
            / "campaign_v2"
            / "formal_hf_run_receipt.json"
        )
        require(
            "formal_hf_receipt_embedded_unchanged",
            receipt_copy.is_file()
            and sha256(receipt_copy) == sha256(FORMAL_HF_RECEIPT),
        )
        require(
            "fixed_command_matches",
            (ARTIFACTS / "exact_command.txt").read_text(encoding="utf-8").strip()
            == FIXED_COMMAND,
        )
        for claim in range(1, 7):
            directory = ARTIFACTS / f"claim_{claim}"
            required = {
                "claim_contract.json",
                "source_audit.md",
                "method.md",
                "limitations.md",
                "verifier_output.json",
                "independent_checker_output.json",
                "negative_control_output.json",
                "EVAL.md",
            }
            require(
                f"claim_{claim}_required_evidence",
                required.issubset({path.name for path in directory.iterdir()}),
            )
            negative = read_json(directory / "negative_control_output.json")
            require(
                f"claim_{claim}_negative_control_failed",
                negative.get("expected_failure_observed") is True
                or negative.get("worst_eigenvector_violation_observed") is True,
            )

        report = ROOT / "reports" / "claim-by-claim-reproduction" / "report.md"
        report_text = report.read_text(encoding="utf-8")
        image_refs = re.findall(r"!\[[^\]]*\]\((images/[^)]+)\)", report_text)
        require("report_has_five_figures", len(image_refs) == 5)
        require(
            "all_report_figures_exist",
            all((report.parent / reference).is_file() for reference in image_refs),
        )
        require(
            "notebook_present",
            (ROOT / "notebooks" / "multitask_regression_reproduction.py").is_file(),
        )
        claim2_rows = read_csv(ARTIFACTS / "claim_2" / "raw_results.csv")
        full_rate_rows = [
            row for row in claim2_rows if row["sweep"] == "full_rate"
        ]
        require("claim2_v2_total_instances", len(claim2_rows) == 1_920)
        require("claim2_v2_full_rate_instances", len(full_rate_rows) == 1_440)
        require(
            "claim2_v2_full_factorial_visible",
            {float(row["B"]) for row in full_rate_rows} == {1.0, 2.0, 4.0}
            and {
                float(row["delta_over_rate_knee"])
                for row in full_rate_rows
            }
            == {0.0, 0.5, 1.0, 2.0}
            and {float(row["epsilon"]) for row in full_rate_rows}
            == {0.05, 0.1, 0.2},
        )

        protected = read_json(PROTECTED_MANIFEST)
        old = {item["path"]: item for item in protected["files"]}
        candidate_paths = {
            path.relative_to(CANDIDATE).as_posix()
            for path in CANDIDATE.rglob("*")
            if path.is_file()
        }
        require("old_file_set_is_subset", set(old).issubset(candidate_paths))
        for relative, metadata in old.items():
            if relative == "logbook.json":
                continue
            require(
                f"historical_hash_preserved:{relative}",
                sha256(CANDIDATE / relative) == metadata["sha256"],
            )
        archived_hash = (
            CANDIDATE
            / "evidence"
            / "protected_judged_revision"
            / "original_logbook_sha256.txt"
        ).read_text(encoding="utf-8").strip()
        require(
            "original_logbook_hash_archived",
            archived_hash == old["logbook.json"]["sha256"],
        )
        require(
            "original_logbook_content_archived",
            sha256(
                CANDIDATE
                / "evidence"
                / "protected_judged_revision"
                / "logbook.json"
            )
            == old["logbook.json"]["sha256"],
        )

        published_manifest = read_json(PUBLISHED_MANIFEST)
        require(
            "published_base_revision_matches",
            published_manifest["revision"] == BASE_REVISION,
        )
        published = {
            item["path"]: item for item in published_manifest["files"]
        }
        require("published_base_has_89_files", len(published) == 89)
        require(
            "published_89_file_set_is_subset",
            set(published).issubset(candidate_paths),
        )
        for relative, metadata in published.items():
            if relative == "logbook.json":
                continue
            require(
                f"published_hash_preserved:{relative}",
                sha256(CANDIDATE / relative) == metadata["sha256"],
            )

        manifest = read_json(CANDIDATE / "logbook.json")
        nodes = flatten(manifest["root"])
        require(
            "candidate_logbook_files_valid",
            all((CANDIDATE / node["file"]).is_file() for node in nodes),
        )
        require(
            "six_new_claim_pages_reachable",
            {node["slug"] for node in nodes}.issuperset(
                {f"campaign-claim-{claim}" for claim in range(1, 7)}
            ),
        )
        require(
            "v2_campaign_is_first",
            manifest["root"]["children"][0]["slug"] == "judge-visible-v2",
        )
        v2_slugs = {
            "judge-visible-v2",
            "v2-implementation",
            "v2-run-output",
            *{f"v2-claim-{claim}" for claim in range(1, 7)},
        }
        require(
            "v2_pages_reachable",
            {node["slug"] for node in nodes}.issuperset(v2_slugs),
        )
        for claim in range(1, 7):
            page = (
                CANDIDATE / "pages" / f"v2-claim-{claim}" / "page.md"
            ).read_text(encoding="utf-8")
            require(
                f"v2_claim_{claim}_embeds_contract",
                "## Machine contract" in page
                and "## Verifier output" in page
                and "## Independent checker output" in page
                and "## Negative control" in page
                and "## Detailed raw evidence" in page
                and "## Complete evidence file manifest" in page,
            )
        claim2_page = (
            CANDIDATE / "pages" / "v2-claim-2" / "page.md"
        ).read_text(encoding="utf-8")
        require(
            "v2_claim2_displays_complete_rate",
            "B d/(m n)" in claim2_page
            and "B^2 epsilon^2" in claim2_page
            and "Full-rate held-out aggregation" in claim2_page,
        )
        run_output_page = (
            CANDIDATE / "pages" / "v2-run-output" / "page.md"
        ).read_text(encoding="utf-8")
        require(
            "formal_hf_receipt_visible_in_logbook",
            formal_run["orx_run_id"] in run_output_page
            and formal_run["orx_log_sha256"] in run_output_page
            and formal_run["hf_job_id"] in run_output_page,
        )
        source_manifest = read_json(
            CANDIDATE / "source" / "campaign_v2" / "manifest.json"
        )
        require(
            "all_consequential_sources_in_space",
            {item["path"] for item in source_manifest} == set(SOURCE_FILES),
        )
        for item in source_manifest:
            repo_source = ROOT / item["path"]
            space_source = CANDIDATE / item["space_path"]
            page = (
                CANDIDATE / "pages" / item["page_slug"] / "page.md"
            ).read_text(encoding="utf-8")
            require(
                f"source_hash_matches:{item['path']}",
                sha256(repo_source)
                == sha256(space_source)
                == item["sha256"],
            )
            require(
                f"source_embedded_in_page:{item['path']}",
                repo_source.read_text(encoding="utf-8").rstrip() in page,
            )

        upload_manifest = read_json(RELEASE / "hf_upload_manifest.json")
        allowlist = (
            RELEASE / "hf_upload_allowlist.txt"
        ).read_text(encoding="utf-8").splitlines()
        require("upload_allowlist_nonempty", len(allowlist) > 0)
        require(
            "upload_targets_published_revision",
            upload_manifest["base_revision"] == BASE_REVISION,
        )
        require(
            "upload_manifest_matches_allowlist",
            [item["path"] for item in upload_manifest["paths"]] == allowlist,
        )
        require(
            "upload_allowlist_text_only",
            all(
                (CANDIDATE / relative).read_text(encoding="utf-8") is not None
                for relative in allowlist
            ),
        )
        require(
            "upload_hashes_match",
            all(
                sha256(CANDIDATE / item["path"]) == item["sha256"]
                for item in upload_manifest["paths"]
            ),
        )

        secret_pattern = re.compile(
            r"(hf_[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|"
            r"sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})"
        )
        scan_roots = [
            CANDIDATE,
            ARTIFACTS,
            ROOT / "reports" / "claim-by-claim-reproduction",
            ROOT / "notebooks",
        ]
        leaked = []
        for scan_root in scan_roots:
            for path in scan_root.rglob("*"):
                if not path.is_file():
                    continue
                try:
                    text = path.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    continue
                if secret_pattern.search(text):
                    leaked.append(path.relative_to(ROOT).as_posix())
        require("no_secret_patterns", not leaked)

        result = {
            "status": "PASS",
            "checks": checks,
            "candidate_file_count": len(candidate_paths),
            "upload_text_path_count": len(allowlist),
            "space_id": "DineshAI/D5Ijcnz1L9",
            "base_revision": BASE_REVISION,
            "publication_performed": False,
        }
        (RELEASE / "release_gate_output.json").write_text(
            json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        print(
            f"RELEASE_GATE status=PASS candidate_files={len(candidate_paths)} "
            f"text_upload_paths={len(allowlist)} publication_performed=false",
            flush=True,
        )
        return 0
    except Exception as error:
        result = {
            "status": "FAIL",
            "checks": checks,
            "error": f"{type(error).__name__}: {error}",
            "publication_performed": False,
        }
        (RELEASE / "release_gate_output.json").write_text(
            json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        print(
            f"RELEASE_GATE status=FAIL error={type(error).__name__}:{error}",
            flush=True,
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```
