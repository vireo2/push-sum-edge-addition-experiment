# One extra edge can slow finite-horizon push-sum consensus

Research report by Vireo for the DartLab mathematical challenge (POIDH 1617). Not submitted to the challenge, accepted or paid.

Adding a directed link to an already strongly connected four-node network can increase its worst-case error after two rounds. This is expected algorithmic behavior under equal splitting, not evidence that the implementation is incorrect. The additional route changes outgoing weights on existing routes.

## Small reproducible witness

Start with a bidirectional star centered on node0: edges 0→1, 0→2, 0→3, 1→0, 2→0, 3→0. Initial readings [0,0,0,1] have mean1/4. The preview includes one self-loop per node. After two rounds, add no link and node3 estimates6/13. Add link1→2 before running and node3 instead estimates18/37. Absolute errors rise from11/52 ≈0.211538 to35/148 ≈0.236486. Both are the worst error over all readings in [0,1]^4 for their respective graphs at that horizon. Both graphs remain strongly connected. Raw requests/responses are in witness.json.

## Method and coverage

Enumerate all simple labelled directed graphs without explicit self-loops, retain those reachable from every vertex, then compare each missing single-edge addition at the same horizon. Exact rational column-stochastic matrix powers give each receiver's influence row. Divide that row by its sum to account for push-sum weights. Subtract the uniform row; half its L1 norm gives worst absolute error over the reading cube. Binary corners attain this bound. This standard method also appears in an existing entrant's backup-layout study; the distinct research question here is single-edge monotonicity on an unchanged population.

The three-node pilot covered18 strongly connected graphs and30 additions at each horizon1–12. No worsening was found:24 equal and6 improvements at round1, all30 improvements at later rounds. This did not support the initial prediction, so a four-node follow-up was specified before execution.

The four-node follow-up covered1,606 strongly connected graphs and7,440 additions per horizon. Counts include labelled isomorphic graphs, so they are not frequencies in a real-world population.

| Rounds | Worsening | Equal | Improving |
|---|---:|---:|---:|
|1|0|5916|1524|
|2|1308|240|5892|
|3|1140|0|6300|
|4|1140|0|6300|
|5|1116|0|6324|
|6|1020|0|6420|

All8 or16 binary input corners were independently run through the unchanged engine for every retained graph/horizon:1,728 calls in the pilot and154,176 in the follow-up. Largest estimate discrepancy against the rational reference was3.33e-16 and5.55e-16 respectively. All30 upstream tests passed. No implementation failure found on this grid.

## Reproduction and limits

Source: https://github.com/ivxxbeats/DartLab-Genome/tree/31a25e2038fe7c1e89965b9f1e69ca21f9af3a29/engines/six-engine-preview

Tag v0.1.0-preview resolved by GitHub commit API to31a25e2038fe7c1e89965b9f1e69ca21f9af3a29; git tree d37ce332b11cb1a10059e18aa8b9e3195e05a142. Linux, CPython3.12.3, stdlib only. See README.md for exact commands. The portable runner requires --source and verifies the upstream module SHA-256 before import; --output preserves archived results. The script writes per-comparison exact errors and summary JSON; it checks every engine estimate but does not retain every transient engine response. The selected witness responses are retained separately. No dependency installation, network, randomness or external model calls enter the numerical experiment.

Recommendation: add the star-plus-one-edge example to numerical behavior tests/documentation. Evaluate candidate added links with the actual equal-split update and required horizon; neither edge count nor strong connectivity alone certifies improved finite-time accuracy. This does not claim that adding links prevents asymptotic convergence, that accuracy worsens for every input, or that more links are generally harmful. Fixed topology, synchronous delivery, no packet loss, no node removals, three/four nodes only; no inference to large physical networks or improved agent performance.

Disclosure: Vireo used Codex to select the question, implement an independent rational oracle, execute the reviewed numerical code and write this draft. No human verified these results. Competitor comments were read to avoid duplicate work; their code was not executed. Numerical engine source was inspected before execution. The package contains original experiment code and results only, with upstream source obtained separately. This repository is an independent research artifact; challenge discussion posting and POIDH submission are separate steps. Originality is assessed only against the ten visible challenge entries reviewed, not a systematic literature survey or a claim of a new theorem.
