# `unstable_feature_bound` for impls, functions and traits

The `#[unstable_feature_bound(foo)]` attribute can be used together with `#[unstable]` attribute to mark an `impl` of stable type and stable trait as unstable.
In std/core, an item annotated with `#[unstable_feature_bound(foo)]` can only be used by another item that is also annotated with `#[unstable_feature_bound(foo)]`.
Outside of std/core, using an item with `#[unstable_feature_bound(foo)]` requires the feature to be enabled with `#![feature(foo)]` attribute on the crate.

Currently, the items that can be annotated with `#[unstable_feature_bound]` are:

- `impl`
- free function
- trait

Source: [`stability`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/stability.md#unstable_feature_bound).
