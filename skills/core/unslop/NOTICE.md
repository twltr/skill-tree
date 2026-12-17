# Sources and licenses

This adaptation was revised on 2026-12-17. [sources.json](sources.json)
identifies the pinned inputs and their hashes. The editing guide is
self-contained. This file records source decisions for maintainers.

| Source | Reviewed revision | Material used | Preserved license |
|---|---|---|---|
| [Lauren Tan, Pstack Unslop](https://github.com/cursor/plugins/blob/ccb5507cec1546dc88135c1139c811e6c59115ba/pstack/skills/unslop/SKILL.md) | `ccb5507cec1546dc88135c1139c811e6c59115ba` | All 28 editing rules with their original IDs. | [MIT, Copyright 2026 Lauren Tan](LICENSE) |
| [Siqi Chen, Humanizer 3.1.0](https://github.com/blader/humanizer/blob/225a6f39ac85f76ee48dbad772ea4abe4ed6c9d8/SKILL.md) | `225a6f39ac85f76ee48dbad772ea4abe4ed6c9d8` | Meaning-preserving revision, reader context, structural repetition and respect for the writer's supplied voice. | [MIT, Copyright 2025 Siqi Chen](licenses/Humanizer-MIT.txt) |
| [Leonardo Flores, Writing Clearly and Concisely](https://github.com/softaworks/agent-toolkit/blob/3027f20f3181758385a1bb8c022d4041dfb4de84/skills/writing-clearly-and-concisely/SKILL.md) | `3027f20f3181758385a1bb8c022d4041dfb4de84` | Concrete language, paragraph focus, parallel comparisons and keeping related words together. | [MIT, Copyright 2026 Leonardo Flores](licenses/Writing-clearly-and-concisely-MIT.txt) |

The original local Unslop import used Cursor commit
`70b2dc8b4b85c8d5648624ca40d692c421fff32f`, Git blob
`229a090708710c36caa0017f8d33e90880dc6846`. Its SKILL.md SHA-256 was
`195411d320b5b328f9f642baf59757ed19aaf0931c0838740e0aca273d538dc1`.
The pinned Cursor revision has the same skill bytes. The adapted guide has its own content.

Writing Clearly and Concisely summarizes William Strunk Jr.'s 1918
*The Elements of Style*. Its composition reference was consulted for those
principles; no book passages are reproduced. Humanizer attributes its pattern
research to Wikipedia's Signs of AI writing. This adaptation takes selected
editorial principles and independently phrases them; it does not reproduce
Wikipedia material or Humanizer's examples.

## How the sources fit together

The first adaptation on 2026-10-09 removed the numbered list and strict
punctuation rules. The 2026-12-08 edit restored eight groups of examples and
guidance for activity labels. The 2026-12-17 revision restores all 28 Pstack
rule IDs, including the original gaps. The examples use local wording.
The numbers in the guide are Pstack IDs. Humanizer has its own numbering.

| Humanizer 3.1.0 IDs | Treatment in the guide |
|---|---|
| 1, 5 | Rule 9 covers staged contrasts. The passage review checks for imaginary objections. |
| 2, 3, 4 | Rules 20, 25 and 32 remove staged openings, dramatic endings and empty aphorisms. |
| 6, 7 | Rule 10 and the passage review cover forced rhythm and repeated openings. |
| 8 | Rule 13 retains Pstack's stricter ban on dash connectors in authored prose. Literal quotations and exact syntax remain protected. |
| 9, 10, 11 | Rules 24 and 29 cover repeated qualifiers and unnamed actors. The passage review adds compound hyphenation. |
| 12, 13, 14 | Rules 7, 26 and 27 address inflated terms and claims. The passage review asks what relationship is supported. |
| 15, 16, 17, 18 | Rules 3, 27, 5 and 8 cover empty trailing phrases, advertising, vague authority and inflated verbs. |
| 19, 20, 21 | Rules 15 through 19 cover emphasis, headings, symbols and quotes. Rule 19 allows required typesetting. |
| 22, 23 | Rules 20 and 22 remove chat residue. The opening and passage review preserve material uncertainty without generic disclaimers. |
| 24, 25, 26 | The passage review removes repeated headings, drafting commentary and background the reader already knows. |

## Local decisions

- Keep the 2026-10-09 guidance on German and English, visual hierarchy,
  useful formatting, requested depth and preserving conditions and uncertainty.
  The German stock phrases are excerpts from that earlier guide.
- Preserve the 2026-10-26 rule against slogan-like pairs and longer patterns
  across the whole deliverable. Check final wording after formatting and
  delegation. Keep factual lists, quotations and ordered instructions.
- Follow the 2026-11-04 English authoring convention. Retain the writer's
  supplied voice without inventing personal reactions. Return finished prose
  by default. No percentage quota, mandatory draft report or automatic
  delegation is needed.
- The native invocation policy in `agents/openai.yaml` remains implicit.
  The imported frontmatter does not govern this package. Policy alone
  cannot establish whether a client selected or applied the skill.
