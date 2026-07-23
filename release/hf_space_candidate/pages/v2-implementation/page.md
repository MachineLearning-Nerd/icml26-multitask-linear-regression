# V2 implementation and pinned environment

The previous judge found no campaign source code in the Space. This page makes
every consequential source file reachable from the logbook tree, while each
child page embeds the complete file as text.

| source | bytes | SHA-256 |
|---|---|---|
| [repro/src/mtr.py](#/v2-source-repro-src-mtr-py) | 13829 | `077880ed0f15367b410f632aea25d3e07f5f7b9279f95ba38fcfd03d890533c6` |
| [repro/src/campaign.py](#/v2-source-repro-src-campaign-py) | 55248 | `4dde5debecadd41023771f9b009284f141dd4f370425435ff72ca3ab17c7e248` |
| [repro/src/independent_check.py](#/v2-source-repro-src-independent-check-py) | 14748 | `34d0e29df0dc6cb7c95c23f839ff3ba952fb3ce4b8740da4c8d2f16ecbdce10f` |
| [repro/src/build_report.py](#/v2-source-repro-src-build-report-py) | 20171 | `0a0316281b5c6154299ec9a4600b55652120b63d0e305587d6f06818326e7ff9` |
| [repro/src/prepare_release.py](#/v2-source-repro-src-prepare-release-py) | 20599 | `649e4851b6ca535c43f9d25fee619017a3e2a9cff61345746b49a7669f09ddb8` |
| [repro/src/release_gate.py](#/v2-source-repro-src-release-gate-py) | 14206 | `85569355127b07f9eed5c0ae7e25579ef0378915bdf83112a2b4ea27a690630c` |
| [repro/src/verify_mtr.py](#/v2-source-repro-src-verify-mtr-py) | 2309 | `4eec850d6cf580e5829b13de9062c690f72999cdd83b7c5ec57fcaf01a66b31c` |
| [pyproject.toml](#/v2-source-pyproject-toml) | 415 | `5121e1d215780c52a712b432bb71206d4a2cb348e1c69531f2dba90563f26385` |
| [uv.lock](#/v2-source-uv-lock) | 168131 | `d97dd22b493193aa34f67c478f8f38b378e39cf4c4a23e5b6333b71d61923e42` |
| [.python-version](#/v2-source-python-version) | 8 | `43fd694bd564dd2215f51a6b23f6a3712834850225e629d7781c81c71076092d` |
| [provenance/formal_hf_run_v2.json](#/v2-source-provenance-formal-hf-run-v2-json) | 2520 | `55fe09f659b3b40fd5c5ec6c371ff2620d1afef8fa82d5310bece369bfd8d73b` |

## Fixed command

```bash
uv run --frozen python repro/src/verify_mtr.py
```

The run command is unchanged across the experiment tree. Python, dependencies,
CPU information, Git SHA, seeds, and the paper-source hash are recorded in
[environment.json](../../evidence/campaign_v2/environment.json).
