# Autodiff CI job: `optional-test-x86_64-gnu-autodiff`

The [`optional-test-x86_64-gnu-autodiff`](https://github.com/rust-lang/rust/blob/HEAD/src/ci/github-actions/jobs.yml) job provides continuous test coverage for
the experimental `autodiff` feature and its integration with LLVM Enzyme.
It is an optional [auto job](auto-builds.md), so a failure does not prevent a
pull request from being merged.

For more context about the feature, see the [autodiff tracking issue](https://github.com/rust-lang/rust/issues/124509) and the
[autodiff internals](../../../high-level-compiler-architecture/autodiff-internals/how-autodiff-works.md) chapter.

## What is tested

The job checks:

- forward- and reverse-mode macro expansion and diagnostics;
- LLVM IR generation for autodiff;
- enforcement of the `autodiff` feature gate.

## Running the job

To run the job in a try build, comment on a pull request:

```text
@bors try jobs=optional-x86_64-gnu-autodiff
```

To run the job locally, run this command from a Rust checkout:

```console
$ cargo run --manifest-path src/ci/citool/Cargo.toml run-local optional-x86_64-gnu-autodiff
```

See [Testing with Docker](running-ci-jobs-locally-with-docker.md) for more information about running CI jobs locally.

## Point of contact

If you have questions or need help with a failure in this job, open a new topic
in the [autodiff Zulip channel](https://rust-lang.zulipchat.com/#narrow/channel/390790-wg-autodiff).
For suspected Enzyme backend failures, see the [autodiff debugging guide](../../../high-level-compiler-architecture/autodiff-internals/llvm-ir-reproducer-of-a-crash.md).

Source: [`autodiff-ci-job`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/autodiff-ci-job.md).
