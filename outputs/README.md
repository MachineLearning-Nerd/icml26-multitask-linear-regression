# Output provenance

There are two output generations in this repository.

## Authoritative current evidence

Use [.openresearch/artifacts/campaign_v2](../.openresearch/artifacts/campaign_v2)
and [publication_gate.json](../publication_gate.json). The v2 campaign
contains the six finite contracts, raw observations, negative controls,
verifier outputs, and the independent checker. Its verdict vector is
`6/6 VERIFIED_SCOPED`.

## Historical compatibility output

[verdict.json](verdict.json) and [verify_run.log](verify_run.log) are
retained from the original small judged surface. They record a historical
4/6 result because Claims 2 and 6 were intentionally fail-closed in that
early toy-scale check. They are useful for explaining the experiment
lineage, but they must not be cited as the current v2 result.

The root `verify_mtr.py` entrypoint may regenerate compatibility files as part
of the frozen workflow. Always use the campaign-v2 summary and its independent
checker when reporting the current status.
