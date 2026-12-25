# Renamed and removed library features

## renamed and removed features

Unstable features can get renamed and removed.
If you rename a feature, you can add `old_name = "old_name"` to the `#[unstable]` attribute.
If you remove a feature, the `#![unstable_removed(feature = "foo", reason = "brief description", link = "link", since = "1.90.0")]`
attribute should be used to produce a good error message for users of the removed feature.

The `link` field can be used to link to the most relevant information on the removal of the feature such as a GitHub issue, comment or PR.

Source: [`stability`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/stability.md#renamed-and-removed-features).
