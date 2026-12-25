# Testing with CI: from push to merge, and how the workflow picks its jobs

The primary goal of our CI system is to ensure that the `main` branch of
`rust-lang/rust` is always in a valid state by passing our test suite.

From a high-level point of view, when you open a pull request at
`rust-lang/rust`, the following will happen:

- A small [subset](pull-request-builds.md) of tests and checks are run after each push to the PR.
  This should help catch common errors.
- When the PR is approved, the [bors](https://github.com/rust-lang/bors) bot enqueues the PR into a [merge queue](https://bors.rust-lang.org/queue/rust).
- Once the PR gets to the front of the queue, bors will create a merge commit
  and run the [full test suite](auto-builds.md) on it.
  The merge commit either contains only one specific PR or it can be a ["rollup"](merging-prs-with-bors-and-rollups.md#rollups) which
  combines multiple PRs together, to reduce CI costs and merge delays.
- Once the whole test suite finishes, two things can happen.
  Either CI fails with an error that needs to be addressed by the developer, or CI succeeds and
  the merge commit is then pushed to the `main` branch.

If you want to modify what gets executed on CI, see [Modifying CI jobs](modifying-ci-jobs.md).

## CI workflow

Our CI is primarily executed on [GitHub Actions](https://github.com/rust-lang/rust/actions), with a single workflow defined
in [`.github/workflows/ci.yml`](https://github.com/rust-lang/rust/blob/HEAD/.github/workflows/ci.yml), which contains a bunch of steps that are
unified for all CI jobs that we execute.
When a commit is pushed to a corresponding branch or a PR, the workflow executes the
[`src/ci/citool`](https://github.com/rust-lang/rust/blob/HEAD/src/ci/citool) crate, which dynamically generates the specific CI jobs that should be executed.
This script uses the [`jobs.yml`](https://github.com/rust-lang/rust/blob/HEAD/src/ci/github-actions/jobs.yml) file as an
input, which contains a declarative configuration of all our CI jobs.

> Almost all build steps shell out to separate scripts. This keeps the CI fairly
> platform independent (i.e., we are not overly reliant on GitHub Actions).
> GitHub Actions is only relied on for bootstrapping the CI process and for
> orchestrating the scripts that drive the process.

In essence, all CI jobs run `./x test`, `./x dist` or some other command with
different configurations, across various operating systems, targets, and platforms.
There are two broad categories of jobs that are executed, `dist` and non-`dist` jobs.

- Dist jobs build a full release of the compiler for a specific platform,
  including all the tools we ship through rustup.
  Those builds are then uploaded
  to the `rust-lang-ci2` S3 bucket and are available to be locally installed
  with the [rustup-toolchain-install-master](https://github.com/kennytm/rustup-toolchain-install-master) tool.
  The same builds are also used
  for actual releases: our release process basically consists of copying those
  artifacts from `rust-lang-ci2` to the production endpoint and signing them.
- Non-dist jobs run our full test suite on the platform, and the test suite of
  all the tools we ship through rustup;
  The amount of stuff we test depends on
  the platform (for example some tests are run only on Tier 1 platforms), and
  some quicker platforms are grouped together on the same builder to avoid wasting CI resources.

Based on an input event (usually a push to a branch), we execute one of three
kinds of builds (sets of jobs).

1. PR builds
2. Auto builds
3. Try builds

Source: [`ci`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/ci.md).
