# Source attribution

2026-12-28 · The opening now separates lasting failures from proof of an edit, including equivalent replacement checks. Test-first feedback follows that decision.

The primary source is the former global AGENTS.md and the explicit revision
decisions. Its original architecture, test strategy, examples and work lifecycle
remain the governing material. Selected techniques from Matt Pocock supplement
that material; they do not replace its vocabulary or workflow ownership.
The 2026-12-13 revision adds a deletion decision table, examples of boundary
sampling and effective contrast, and checks for lost fault detection during
suite reduction. These are local additions.

The maintenance budget records the owner's preference for test lines as a
share of production plus tests. The 2026-12-17 revision restores the original
test design and diagnosis guidance alongside the decisions for pruning suites.
The subsequent feedback example favors refining an existing case when that
preserves its protection and captures the missed distinction.

The revised replay and input compatibility examples are local additions.
They distinguish test value from preserving accidental historical behavior.

The following sources record the upstream additions and are not mandatory runtime reading.

- https://github.com/mattpocock/skills/blob/3cca18b368ae95cdbdebbff572ccafa662551015/skills/engineering/tdd/SKILL.md
- https://github.com/mattpocock/skills/blob/3cca18b368ae95cdbdebbff572ccafa662551015/skills/engineering/diagnosing-bugs/SKILL.md

The following notice applies to the adapted upstream material. It does not
assign a license to the other material in this repository.

MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
