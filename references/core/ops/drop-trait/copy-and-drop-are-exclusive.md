# `Drop`: exclusive with `Copy`

## `Copy` and `Drop` are exclusive

You cannot implement both [`Copy`](../../marker/copy-trait/copy-trait.md) and `Drop` on the same type. Types that
are `Copy` get implicitly duplicated by the compiler, making it very
hard to predict when, and how often destructors will be executed. As such,
these types cannot have destructors.

Source: [`drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/drop.rs#L209).
