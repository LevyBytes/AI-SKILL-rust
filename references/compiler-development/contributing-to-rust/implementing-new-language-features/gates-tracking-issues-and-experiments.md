# The logistics of writing features: warning cycles, gates, tracking issues and lang experiments

There are a few "logistical" hoops you might need to go through
in order to implement a feature in a working way.

## Warning Cycles

In some cases, a feature or bugfix might break some existing programs in some edge cases.
In that case,
you'll want to do a crater run to assess the impact and possibly add a future-compatibility lint,
similar to those used for [edition-gated lints](../../supporting-infrastructure/errors-and-lints/lints/edition-and-feature-gated-lints.md#edition-gated-lints).

## Stability

We [value the stability of Rust](https://github.com/rust-lang/rfcs/blob/master/text/1122-language-semver.md).
Code that works and runs on stable should (mostly) not break.
Because of that,
we don't want to release a feature to the world with only team consensus and code review -
we want to gain real-world experience on using that feature on nightly,
and we might want to change the feature based on that experience.

To allow for that,
we must make sure users don't accidentally depend on that new feature -
otherwise,
especially if experimentation takes time or is delayed and the feature takes the trains to stable,
it would end up de facto stable
and we'll not be able to make changes in it without breaking people's code.

The way we do that is that we make sure all new features are feature gated -
they can't be used without enabling a feature gate (`#[feature(foo)]`),
which can't be done in a stable/beta compiler.
See the [stability in code](adding-a-feature-gate-in-code.md) section for the technical details.

Eventually, after we gain enough experience using the feature, make the necessary changes,
and are satisfied, we expose it to the world using the stabilization process described [here](../stabilizing-language-features/before-the-stabilization-pr.md).
Until then, the feature is not set in stone:
every part of the feature can be changed, or the feature might be completely rewritten or removed.
Features do not gain tenure by being unstable and unchanged for long periods of time.

## Tracking Issues

To keep track of the status of an unstable feature,
the experience we get while using it on nightly,
and of the concerns that block its stabilization,
every feature-gate needs a tracking issue.
When creating issues and PRs related to the feature, reference this tracking issue,
and when there are updates about the feature's progress, post those to the tracking issue.

For features that are part of an accept RFC or approved lang experiment,
use the tracking issue for that.

For other features, create a tracking issue for that feature.
The issue title should be "Tracking issue for YOUR FEATURE".
Use the ["Tracking Issue" issue template](https://github.com/rust-lang/rust/issues/new?template=tracking_issue.md).

## Lang experiments

To land in the compiler,
features that have user-visible effects on the language (even unstable ones)
must either be part of an accepted RFC or an approved [lang experiment](https://lang-team.rust-lang.org/how_to/experiment.html).

To propose a new lang experiment,
open an issue in `rust-lang/rust` that describes the motivation and the intended solution.
If it's accepted, this issue will become the tracking issue for the experiment,
so use the tracking issue [template](https://github.com/rust-lang/rust/issues/new?template=tracking_issue.md) while also including these other details.
Nominate the issue for the lang team and CC `@rust-lang/lang` and `@rust-lang/lang-advisors`.
When the experiment is approved, the tracking issue will be marked as `B-experimental`.

Feature flags related to a lang experiment must be marked as `incomplete`
until an RFC is accepted for the feature.

Source: [`implementing-new-features`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/implementing-new-features.md#the-logistics-of-writing-features).
