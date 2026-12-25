# Contribution procedures: bug reports and where the others are documented

## Bug reports

While bugs are unfortunate, they're a reality in software.
We can't fix what we don't know about, so please report liberally.
If you're not sure if something is a bug, feel free to open an issue anyway.

**If you believe reporting your bug publicly represents a security risk to Rust users,
please follow our [instructions for reporting security vulnerabilities](https://www.rust-lang.org/policies/security)**.

If you're using the nightly channel, please check if the bug exists in the
latest toolchain before filing your bug.
It might be fixed already.

If you have the chance, before reporting a bug, please [search existing issues](https://github.com/rust-lang/rust/issues?q=is%3Aissue),
as it's possible that someone else has already reported your error.
This doesn't always work, and sometimes it's hard to know what to search for, so consider this
extra credit.
We won't mind if you accidentally file a duplicate report.

Similarly, to help others who encountered the bug find your issue, consider
filing an issue with a descriptive title, which contains information that might be unique to it.
This can be the language or compiler feature used, the
conditions that trigger the bug, or part of the error message if there is any.
An example could be: **"impossible case reached" on lifetime inference for impl
Trait in return position**.

Opening an issue is as easy as following [this link](https://github.com/rust-lang/rust/issues/new/choose) and filling out the fields
in the appropriate provided template.

## Other procedures

Other contribution procedures are documented with the parts of the guide that own them:

- For routine changes or large, cross-cutting pull requests, see [normal code changes](../getting-started/pull-requests.md#bug-fixes-or-normal-code-changes), [PR lifecycle](pr-lifecycle/before-review.md), and [pull request guidance](../getting-started/pull-requests.md#pull-requests).

- For new features, major changes, and breaking changes, see [Implementing new language features](implementing-new-language-features/release-channels-and-approval.md) and [Procedures for breaking changes](procedures-for-breaking-changes/when-and-how-to-break-code.md).

- For performance-sensitive changes, see [Performance testing](../building-and-debugging-rustc/testing-the-compiler/performance-testing.md#performance-considerations).

- For compiler documentation, see [Contributing documentation](../building-and-debugging-rustc/how-to-build-and-run-the-compiler/building-documentation.md#contributing-documentation).

- For issue triage, see [Issue triage](../getting-started/where-to-start.md#issue-triage).

- For guidance on LLM usage, see [Running LLMs](running-llms/policy-and-main-risks.md).

- For changes to this guide itself, see [Writing rustc-dev-guide documentation](writing-rustc-dev-guide-documentation.md).

- For external dependencies, see [Using external repositories](using-external-repositories/crate-subtree-or-submodule.md).

- For further resources, see [About this guide](../about-this-guide.md#other-places-to-find-information).

Source: [`contributing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/contributing.md).
