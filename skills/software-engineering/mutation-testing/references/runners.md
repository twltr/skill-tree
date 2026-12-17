# Selecting mutations and covering tests

Check the installed runner version and project configuration. Start with one
changed function or narrow range. Select tests that reach that decision and
check what the runner actually collected. A narrower test filter can hide
coverage. Stop a variant after a relevant failure unless the task needs the
full set of detecting tests.

## Python with pytest

Set `source_paths` and `pytest_add_cli_args_test_selection` for the target,
then use a pattern such as `mutmut run "my_module.my_function*"`. On Python
3.12 and later, current mutmut can select tests by executed statement.
Windows starts a new Python process for each variant, making scope especially
important. See [mutmut configuration and selection](https://mutmut.readthedocs.io/en/latest/).

## Angular and TypeScript

For StrykerJS with Karma, restrict `mutate` to a range such as
`src/rule.ts:12-24` and use `coverageAnalysis: "perTest"`. Incremental runs
with Karma can miss edits to assertions when test names stay the same.
Force a fresh run of the affected mutations in that case. See
[Angular setup](https://stryker-mutator.io/docs/stryker-js/guides/angular/),
[configuration](https://stryker-mutator.io/docs/stryker-js/configuration/)
and [incremental results](https://stryker-mutator.io/docs/stryker-js/incremental/).

## C# and .NET

In Stryker.NET, restrict `mutate` to the affected file and `test-case-filter`
to relevant tests. Use `coverage-analysis` with `perTest`, or pay the startup
cost of `perTestInIsolation` for better attribution around static initialization.
If variants with disjoint test sets interfere in a combined run, use
`disable-mix-mutants` where supported. Check compilation failures and constant
expression limitations separately. See [configuration](https://stryker-mutator.io/docs/stryker-net/configuration/)
and [mutant schemata](https://stryker-mutator.io/docs/stryker-net/technical-reference/mutant-schemata/).

## Reusing results

Invalidate affected results when tests, dependencies, environment or toolchain
change outside the runner's detection. Label any reused result with the inputs
that still match. If in doubt, rerun the affected scope.
