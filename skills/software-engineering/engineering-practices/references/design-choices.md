# From a product promise to a design decision

## Whose outcome matters?

Start with one affected journey. In an existing product, use its spec and
evidence. For a new product, identify the few scenarios that would change the
architecture if they failed. Ask for a decision only where an unresolved
trade-off would change the result.

| Perspective | What can constrain the design? | Useful evidence |
|---|---|---|
| Person using it | What must they finish? What counts as loss, delay or an irreversible mistake? | Observed journey, support case, acceptance example |
| Owner or sponsor | Which outcome justifies the product? What operating cost, deadline or dependency is acceptable? | Priority, budget, terms or explicit decision |
| Operator and maintainer | Who diagnoses a failed operation, restores data and supports the oldest client? | Incident, on-call capability, release and recovery history |
| Affected third party | Whose data or work could change without them using this interface? Who has authority to decide? | Data flow, role model, actual integration agreement |
| Downstream developer | Which defaults, errors, versions and timing assumptions are already relied on? | Call sites, contracts and examples from real consumers |

## Which guarantees constrain the design?

Describe a consequential scenario as **actor → event → conditions → response
→ observable limit**. Separate importance to the outcome from uncertainty
about delivering it. The [SEI utility tree](https://www.sei.cmu.edu/library/file_redirect/2000_005_001_13706.pdf#page=30)
informs this comparison. A short change rarely needs a formal exercise.

### Example 1 · A game has two very different buttons

> **Assumption** · The pause menu can appear during a ranked match.
> The player may leave the menu just as the server ends the match.

| Change | Failure that matters | Decision |
|---|---|---|
| Change the settings icon | The replacement loses its accessible name or focus indicator | Reuse the control. Check the rendered states. |
| Change the shared “Leave” action | A pending leave can count as a second forfeit after reconnect | Identify who commits the result and how a retry is recognized. |
| Change how the match resumes | An old client snapshot can overwrite the final score | Settle precedence and replay a late reconnect before choosing storage. |

High importance can require strong verification even if the implementation
is obvious. High uncertainty warrants investigation only where the answer
could change the work. Preserve binding quality targets in either case.

## Which experience must survive?

- **Interaction** · Locate existing components, design tokens, content rules
  and supported input methods. Check keyboard, touch, focus, motion settings,
  localization or assistive technology where the changed path depends on them.
- **State** · Follow loading, empty, stale, offline, failure and retry states.
  Which data can remain visible? What may the user safely attempt again?
- **Perception** · Identify the device, network, frame budget and point where
  the user can actually act. Measure that moment on a representative path.
- **Scope** · Find every consumer of a shared change. A one-screen variant can
  be safer than changing a default used for unrelated actions.

Start with the product's own design system and supported clients. Use
[WCAG 2.2](https://www.w3.org/TR/WCAG22/) to locate the relevant web success
criterion. Verify the interaction in the product. A reference alone proves
nothing about the rendered result.
