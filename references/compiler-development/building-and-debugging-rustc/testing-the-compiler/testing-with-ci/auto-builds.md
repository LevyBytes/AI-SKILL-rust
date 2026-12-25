# Auto builds: the full test suite before a merge

Before a commit can be merged into the `main` branch, it needs to pass our complete test suite.
We call this an `auto` build.
This build runs tens of CI jobs that exercise various tests across operating systems and targets.
The full test suite is quite slow;
it can take several hours until all the `auto` CI jobs finish.

Most platforms only run the build steps, some run a restricted set of tests;
only a subset run the full suite of tests (see Rust's [platform tiers](https://forge.rust-lang.org/release/platform-support.html#rust-platform-support)).

Auto jobs are defined in the `auto` section of [`jobs.yml`](https://github.com/rust-lang/rust/blob/HEAD/src/ci/github-actions/jobs.yml).
They are executed on the [`automation/bors/auto`](https://github.com/rust-lang/rust/tree/automation/bors/auto) branch under the `rust-lang/rust` repository,
and the final result will be reported via a comment made by bors on the corresponding PR.
The live results can be seen on [the GitHub Actions workflows page](https://github.com/rust-lang/rust/actions).

At any given time, at most a single `auto` build is being executed.
Find out more in [Merging PRs serially with bors](merging-prs-with-bors-and-rollups.md).

Normally, when an auto job fails, the whole CI workflow immediately ends.
However, it can be useful to
create auto jobs that are "non-blocking", or optional, to test them on CI for some time before blocking
merges on them.
This can be useful if those jobs can be flaky.

To do that, prefix such a job with `optional-`, and set `continue_on_error: true` for it in [`jobs.yml`](https://github.com/rust-lang/rust/blob/HEAD/src/ci/github-actions/jobs.yml).

Source: [`ci`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/ci.md#auto-builds).
