# Complete source — `pyproject.toml`

- SHA-256: `5121e1d215780c52a712b432bb71206d4a2cb348e1c69531f2dba90563f26385`
- Bytes: `415`
- [raw source](../../source/campaign_v2/pyproject.toml)

```toml
[project]
name = "icml26-repro-d5ijcnz1l9-multitask-regression"
version = "0.1.0"
description = "Claim-by-claim reproduction of arXiv:2605.17126"
requires-python = ">=3.12,<3.13"
dependencies = [
    "ipython>=9.4,<10",
    "jupyter>=1.1,<2",
    "marimo>=0.14,<1",
    "matplotlib>=3.10,<4",
    "numpy>=2.3,<3",
    "pandas>=2.3,<3",
    "scikit-learn>=1.7,<2",
    "scipy>=1.16,<2",
]

[tool.uv]
package = false
```
