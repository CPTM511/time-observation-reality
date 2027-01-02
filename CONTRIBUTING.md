# How to challenge a result

[Research standards](paper/README.md#evidence-standards) · [Current milestone](https://github.com/CPTM511/time-observation-reality/milestone/1) · [Report a counterexample or replication](https://github.com/CPTM511/time-observation-reality/issues/new/choose)

Write all materials in English, including complete mathematical derivations, source notes, figure labels and release files. Keep original data unchanged. This repository is public. See the [edition notes](EDITION.md) for how to report a translation error.

## Start with a claim that could fail

Identify the tag, hypothesis or section, mathematical and physical premises, closest competing account and smallest discriminating test. State what would change the conclusion. If two explanations are observationally equivalent, a proof of that equivalence or a documented evidence gap can complete the study.

For unseen data, record the analysis plan, exclusions, error budget and failure conditions before inspecting results. Mark retrospective checks as such. Label the type of support using the charter. E1 through E7 describe different kinds of evidence. When adding a mechanism, include a control that removes it. Retain earlier failed predictions and state which narrower claims survive.

## Keep the project overview current

Keep the [homepage](README.md) focused on the purpose, evidence, open questions and ways to contribute. When a finding changes the overall picture, revise the relevant conclusion in place. Refresh [Current investigation](README.md#current-investigation) with the question, strongest result, limitation and next test. Check that the collaboration links still lead to useful work.

Put longer explanations and figures under the matching question in the [illustrated guide](research/README.md). Keep the complete derivation in its research note, the changing judgments in [STATUS.md](STATUS.md) and the dated sequence in [CHANGELOG.md](CHANGELOG.md). This keeps the opening useful to a first-time reader as the research grows.

## Maintain the research record

1. Give sources stable IDs in [sources.jsonl](evidence/sources.jsonl). Include original locations, what each item supports and its limitations. Record licenses, selection criteria, input digests and transformations.
2. Check [question IDs](evidence/questions.json), [competing explanations](evidence/competition.json) and the [English register](evidence/register.en.json). Keep [technical metadata](appendix/catalog.json) and [English section titles](appendix/titles.en.json) aligned. Never reuse an ID for a different claim.
3. Explain changes to the assessment in [STATUS.md](STATUS.md) and update relevant text, tests and sources. Distinguish the original judgments from later revisions. Hypotheses H01 to H18 and technical chapters such as H.1 use different identifiers.
4. Regenerate affected files, inspect the diff, and run verification in the [core environment](REPRODUCING.md).

```sh
python tools/index.py --write
python tools/figure.py
python tools/clock_figure.py
python tools/record_figure.py
python tools/history_figure.py
python tools/space_figure.py
python tools/recurrent_figure.py
python tools/forecast_figure.py
python tools/past_figure.py
python tools/relations_figure.py
python tools/window_figure.py
python tools/orientation_figure.py
python tools/collision_figure.py
python tools/dimension_figure.py
python tools/expansion_figure.py
python tools/capture_figure.py
python tools/volume_figure.py
python tools/separation_figure.py
python tools/renewal_figure.py
python tools/growth_figure.py
python tools/standards_figure.py
python tools/scattering_figure.py
python tools/order_figure.py
python tools/repair_figure.py
python tools/archive_figure.py
python tools/disjoint_figure.py
python tools/common_figure.py
python tools/ancestry_figure.py
python tools/loop_figure.py
python tools/news_figure.py
python tools/hands_figure.py
python tools/assembly_figure.py
python tools/contact_figure.py
python tools/renewal_body_figure.py
python tools/copying_figure.py
python tools/distance_figure.py
python tools/trace_figure.py
python tools/event_figure.py
python tools/separation_memory_figure.py
python tools/phase_memory_figure.py
python tools/return_time_figure.py
python tools/twin_origin_figure.py
python tools/shared_spin_figure.py
python tools/shared_renewal_figure.py
python tools/writing_repair_figure.py
python tools/collision_evidence_figure.py
python tools/age_order_figure.py
python tools/between_records_figure.py
python tools/reuse_records_figure.py
python tools/common_assembly_figure.py
python tools/local_pasts_figure.py
python tools/returning_carriers_figure.py
python tools/verify.py
python tools/replay.py --peaks
git diff --stat
```

## Publish a versioned snapshot

Use a new version for each substantive research iteration. Use a patch version for corrections and editorial changes. The original charter V1.0 and the repository version are independent. Version numbers do not estimate progress toward unification.

- Update `VERSION`, `CITATION.cff` and the first dated entry in `CHANGELOG.md` using `## vX.Y.Z · YYYY-MM-DD`. Add `releases/vX.Y.Z.md` with changed judgments, limitations, test results and related issues. Use permanent tag links.
- For a verified interim study within an unfinished milestone, append `-alpha.N` with a positive sequence number to the upcoming version. Publish as a prerelease. Keep the completed milestones and earlier releases intact.
- List the release files in `releases/vX.Y.Z.json`. Each entry contains `path`, `bytes` and `sha256`. Only PDF or ZIP files directly under `paper/` or `dist/` are eligible. Use an empty list for a release without new attachments. Refer to earlier assets by their original release. To preflight v0.1.0 first place its two downloaded ZIP files in `dist/`.
- Run `python tools/release.py`. The default is an offline preflight with local checksum generation. Review the files, excluding credentials, private conversations, identifying information and unauthorized materials. Commit and push the reviewed revision to the public repository.
- Run `python tools/release.py --publish` from a clean main checkout with Git and an authenticated GitHub CLI. It replays the selected calculations, checks the remote and commit, creates an annotated tag and release, and checks uploaded assets. Preserve existing tags. If interrupted, inspect the tag, draft and assets before recovery.
- Fetch the published tag into a separate checkout, verify the remote commit and asset digests, and rerun the checks. Link results back to the issue, including unresolved alternatives.

Regular drafts can be saved as commits. Publication is an explicit step. The default verification commands run offline. Creating a public release requires an explicit publish command.
