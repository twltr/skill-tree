# Bundle regression tests by evidence

Use this method when several changes, consumers or environments need checking.
It reduces repeated setup while keeping each result tied to the behavior and
inputs it actually covers.

## Choose the next check

1. State the behavior claim, affected consumers and cheapest check that should
   fail for the suspected regression. At the edit, add or run its focused
   counterexample with the relevant fast tests.
2. Once a shared contract is stable, check the consumers and interactions that
   depend on it together. Add another consumer or version when the affected
   dependency or support line makes its behavior distinct.
3. Before an operational proof, build one candidate for each changed artifact
   and supported line. Record its identity, then use that same candidate across
   the agreed functional cases. Do not rebuild it once per case.
4. Reproduce an unexpected result with the smallest failed case. Combine
   independent fixes to the same package, rebuild the changed candidate, and
   renew only the evidence whose inputs or claim it invalidated.

## Reuse evidence only when its inputs match

Record the inputs that matter to the claim: source revision, dependencies,
toolchain, configuration, test data and procedure. Keep each distinct user role,
permission set or operating mode as a separate case when it changes the behavior
under test. A single candidate can serve many cases; a result for one case does
not stand in for another.

Reuse a result only when its relevant inputs and claim are unchanged. A source
edit invalidates checks that depend on that source; a changed fixture invalidates
the cases using it; a new runtime or dependency invalidates results whose
behavior depends on it. Do not erase unrelated evidence. Keep authentication
caches and private data out of reusable test state. If a write has an unknown
outcome, establish its state before retrying.

## Examples by stack

- **Python / pytest:** select the affected file or test ID. Include the relevant
  fixture users when a shared fixture changes; a name filter alone does not
  discover those dependencies. See [pytest test selection](https://docs.pytest.org/en/stable/how-to/usage.html#specifying-which-tests-to-run).
- **Angular:** run affected specs in the same available test process where the
  toolchain supports it. For changes shared through the project graph, include
  affected projects; separately maintained portal repositories may sit outside
  that graph. See [Angular test commands](https://angular.dev/cli/test) and
  [Nx affected](https://nx.dev/docs/features/ci-features/affected).
- **.NET:** filter to the changed project and target framework, then include
  its dependent tests. `--no-build` is valid only when suitable binaries already
  exist. See [dotnet test filtering](https://learn.microsoft.com/en-us/dotnet/core/testing/selective-unit-tests).
- **GitLab merge trains:** use the combined-pipeline result for the exact
  queued changes it tested. Multiple combined pipelines may run, so coordinate
  expensive lab work separately. See [merge trains](https://docs.gitlab.com/ci/pipelines/merge_trains/).

Treat these as selection patterns, not a universal test matrix. A wider run is
appropriate when dependencies are unclear or an interaction is the risk. Label
build, local test, operational proof and business acceptance separately.
