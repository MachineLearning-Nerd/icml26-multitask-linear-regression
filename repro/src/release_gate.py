"""Fail-closed validation of report, evidence, and additive Space candidate."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
ARTIFACTS = ROOT / ".openresearch" / "artifacts" / "campaign_v1"
CANDIDATE = ROOT / "release" / "hf_space_candidate"
RELEASE = ROOT / "release"
PROTECTED_MANIFEST = ROOT / "provenance" / "protected_space_manifest.json"
FIXED_COMMAND = "uv run --frozen python repro/src/verify_mtr.py"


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

        upload_manifest = read_json(RELEASE / "hf_upload_manifest.json")
        allowlist = (
            RELEASE / "hf_upload_allowlist.txt"
        ).read_text(encoding="utf-8").splitlines()
        require("upload_allowlist_nonempty", len(allowlist) > 0)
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
            "base_revision": "d1b760f8924ad96e1cdebe531b9cd89ceadbc8fb",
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
