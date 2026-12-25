# `clippy::manual_contains` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.87.0.

Message: unnecessary `iter().any()` on slices that can be replaced with `contains()`

## What it does

Checks for usage of `iter().any()` on slices when it can be replaced with `contains()` and suggests doing so.

## Why is this bad?

`contains()` is more concise and idiomatic, while also being faster in some cases.

## Example

```rust,no_run
fn foo(values: &[u8]) -> bool {
    values.iter().any(|&v| v == 10)
}
```

Use instead:

```rust,no_run
fn foo(values: &[u8]) -> bool {
    values.contains(&10)
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1827).
