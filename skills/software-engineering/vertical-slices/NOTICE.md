# Source attribution

The primary source is the former global AGENTS.md and the explicit revision
decisions. Its original architecture, test strategy, examples and work lifecycle
remain the governing material. Selected techniques from Matt Pocock supplement
that material; they do not replace its vocabulary or workflow ownership.
The following sources record those additions and are not mandatory runtime reading.

- https://github.com/mattpocock/skills/blob/3cca18b368ae95cdbdebbff572ccafa662551015/skills/engineering/domain-modeling/SKILL.md
- https://github.com/mattpocock/skills/blob/3cca18b368ae95cdbdebbff572ccafa662551015/skills/engineering/codebase-design/SKILL.md

Changes on 2026-11-10: the locally authored worked examples were replaced or
added (a layered-to-capability discount example, before/after declarations for
"one name, one job", a `None` that hides an outage, a concrete plan-change
invariant and a Shared Machinery contrast), and repeated prose was tightened.
The adapted techniques are unchanged in substance.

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

The navigation examples draw on [Spring Boot's code structure](https://docs.spring.io/spring-boot/reference/using/structuring-your-code.html)
and [Spring Modulith's boundaries](https://docs.spring.io/spring-modulith/reference/fundamentals.html).
The Angular example follows the NgRx guides to [Store](https://ngrx.io/guide/store/),
[feature creators](https://ngrx.io/guide/store/feature-creators) and
[effects](https://ngrx.io/guide/effects). The match and order layouts and
the refresh policy are original illustrations. They introduce no framework
dependency or mandatory directory depth.

The 2026-12-18 revision distinguishes a common entry from expanding families
of operations and variants. [Production examples](references/module-boundaries.md)
links the inspected revisions of Playwright, Medusa, Grafana and Django.
The examples describe selected paths and behavior in original prose. The
Angular layout is a local design choice within a feature, informed by the
[Angular style guide](https://angular.dev/style-guide#organize-your-project-by-feature-areas).
Its specific internal directories are not a framework requirement.

The export and scheduling exercises are original examples developed from
local design trials. They illustrate extension choices and hypothetical
failures. They are separate from the four inspected upstream codebases.

The 2026-12-18 monitoring example now distinguishes locating a rule in a
module from containing its failures during execution. The provider and
credential scenarios are illustrative and define no universal retry policy.

The same revision adds a check on assumptions between assembled parts.
The duplicate-delivery case is an illustrative contract mismatch.
