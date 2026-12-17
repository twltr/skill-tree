# Measuring test maintenance

**Aim for 30% tests. Treat 40% as the ceiling.** This is a local maintenance
policy. Review waste at any size. Never add tests to fill a quota.

| Count the same scope before and after | Include |
|---|---|
| P | Maintained production lines |
| T | Maintained tests, test helpers, doubles and hand-written fixtures |
| Test share | `100 × T / (P + T)`. With 60,000 production and 40,000 test lines the share is 40%. |

Use physical lines and one counting method. Exclude generated output, vendor
code and documentation from both sides. Identify ambiguous files and separate
generated case counts. Above 40%, prioritize the largest low-value groups.
In an audit, propose the cuts. In an authorized cleanup, make them.
Report any remaining excess and the specific failure each exception protects.
At fixed P, 40% permits at most `floor(2 × P / 3)` test lines. Use the
difference to estimate the review scope. Never sacrifice a unique critical
check for a percentage.
