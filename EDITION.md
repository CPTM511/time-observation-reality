# About the English edition

[Working paper](paper/working-paper.md) · [Historical papers](history/README.md) · [Technical companion](appendix/README.md) · [Report an error](https://github.com/CPTM511/time-observation-reality/issues/new)

This page describes the v0.1.2 translation baseline. Subsequent research appears in the [version history](CHANGELOG.md) and is outside that offline archive. The English edition follows the project as it stood at v0.1.1. The [current assessment](STATUS.md) takes precedence when a later analysis revises an earlier claim. Historical texts preserve the reasoning at the time of writing.

| Collection | English text | Comparison point |
|---|---|---|
| Main paper | [17 sections](paper/working-paper.md) and [print edition](paper/working-paper-en.pdf) | Working paper dated 23 December 2026 |
| Research files | [Studies A–T](paper/STUDIES.md), charter, technical notes and review | 124 source documents under `paper/`, including the main text |
| Technical companion | [227 sections](appendix/README.md) in eleven chapters | Section IDs and mathematical expressions |
| Research plans | [17 analysis plans](plans/README.md) | Original dates, scope and limitations |
| Evidence | [18 hypotheses](evidence/README.md), 57 questions and 440 source records | Stable identifiers, source URLs and assigned questions |
| Historical series | [49 complete papers](history/README.md) comprising 830 source pages | 42 translations covering 702 pages, plus seven original English PDFs covering 128 pages |

## How the texts were prepared

The main paper was translated section by section, carrying the original equations and citation targets into the English text. The historical series was recovered from the sources used to typeset the PDFs. Each translated page has a stable page heading. Tables and displayed equations appear as text, and diagrams were drawn again using the original plotting instructions with English labels. Page numbers refer to the original PDFs. The English text reflows on screen.

The offline reader also restores the 42 interactive figures from the archived technical companion. Labels, controls and messages are in English. The numerical data and calculations come from the original reader. Follow the link above each figure to check the corresponding chapter.

Translation of the wider collection used local machine translation, a technical glossary and a second language-model pass, with editorial corrections to selected passages. The tools used included [OPUS-MT](https://huggingface.co/sankity/opus-mt-zh-en-ct2-int8) and [Qwen3](https://huggingface.co/mlx-community/Qwen3-1.7B-4bit). The repository contains the texts and research artifacts. The model weights are separate.

**The translations are provisional.** Automated comparisons can detect missing mathematical expressions, changed identifiers and broken links. They cannot establish the meaning of a quantifier, the direction of a conditional or the validity of a proof. Independent technical review of every passage remains open. When quoting a delicate claim, compare the source, the stated assumptions and the cited primary work.

## Trace a passage

- For an early paper, record its series, ID and page. The [historical catalog](history/catalog.json) gives the source PDF digest. The [original v0.1.0 release](https://github.com/CPTM511/time-observation-reality/releases/tag/v0.1.0) retains the Chinese-language archive, original PDFs and interactive readers.
- For the working paper, studies and companion, record the path and section. The [edition manifest](readers/coverage.json) maps each current path to its original Git blob at [v0.1.1](https://github.com/CPTM511/time-observation-reality/tree/v0.1.1). The original files and tagged releases remain unchanged.
- For a citation, use the permanent source ID and the primary record it links to. Source notes are the project's interpretation of that work.
- For a correction, give the tag, page or section, disputed phrase, proposed English wording and any consequence for the conclusion. Please flag a reversed inequality or a missing hypothesis explicitly.

Run `python3 tools/verify.py` to check this edition. See [Reproduction](REPRODUCING.md) for separate numerical tests.
