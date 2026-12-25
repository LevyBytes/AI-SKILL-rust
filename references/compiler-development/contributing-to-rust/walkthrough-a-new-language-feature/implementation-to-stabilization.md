# Walkthrough: implementation, refining and stabilization

## Implementation

To make a change to the compiler, open a PR against the [rust-lang/rust](https://github.com/rust-lang/rust) repo.

Depending on the feature/change/bug fix/improvement, implementation may be
relatively-straightforward or it may be a major undertaking.
You can always ask for help or mentorship from more experienced compiler devs.
Also, you don't have to be the one to implement your feature;
but keep in mind that if you don't, it might be a while before someone else does.

For the `?` macro feature, I needed to go understand the relevant parts of
macro expansion in the compiler.
Personally, I find that [improving the
comments](https://github.com/rust-lang/rust/pull/47732) in the code is a helpful way of making sure I understand
it, but you don't have to do that if you don't want to.

I then [implemented](https://github.com/rust-lang/rust/pull/47752) the original feature, as described in the RFC.
When a new feature is implemented, it goes behind a _feature gate_, which means that
you have to use `#![feature(my_feature_name)]` to use the feature.
The feature gate is removed when the feature is stabilized.

**Most bug fixes and improvements** don't require a feature gate.
You can just make your changes/improvements.

See [PR Lifecycle](../pr-lifecycle/before-review.md) for information about how to open a PR and get it merged.

If you are not doing a new feature or something like that (e.g. if you are
fixing a bug), then that's it!
Thanks for your contribution :)

## Refining your implementation

As people get experience with your new feature on nightly, slight changes may
be proposed and unresolved questions may become resolved.
Updates/changes go through the same process for implementing any other changes, as described
above (i.e. submit a PR, go through review, wait for `@bors`, etc).

Some changes may be major enough to require an FCP and some review by Rust team members.

For the `?` macro feature, we went through a few different iterations after the
original implementation: [1](https://github.com/rust-lang/rust/pull/49719), [2](https://github.com/rust-lang/rust/pull/51336), [3](https://github.com/rust-lang/rust/pull/51587).

Along the way, we decided that `?` should not take a separator, which was
previously an unresolved question listed in the RFC.
We also changed the disambiguation strategy: we decided to remove the ability to use `?` as a
separator token for other repetition operators (e.g. `+` or `*`). However,
since this was a breaking change, we decided to do it over an edition boundary.
Thus, the new feature can be enabled only in edition 2018. These deviations
from the original RFC required [another FCP](https://github.com/rust-lang/rust/issues/51934).

## Stabilization

Finally, after the feature had baked for a while on nightly, a language team member
[moved to stabilize it](https://github.com/rust-lang/rust/issues/48075#issuecomment-433177613).

A _stabilization report_ needs to be written that includes

- brief description of the behavior and any deviations from the RFC
- which edition(s) are affected and how
- links to a few tests to show the interesting aspects

The stabilization report for our feature is [here](https://github.com/rust-lang/rust/issues/48075#issuecomment-433243048).

After this, [a PR is made](https://github.com/rust-lang/rust/pull/56245) to remove the feature gate, enabling the feature by
default (on the 2018 edition).
A note is added to the [Release notes](https://github.com/rust-lang/rust/blob/HEAD/RELEASES.md) about the feature.

Steps to stabilize the feature can be found at [Stabilizing Features](../stabilizing-language-features/before-the-stabilization-pr.md).

Source: [`lang-feature`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/walkthroughs/lang-feature.md#implementation).
