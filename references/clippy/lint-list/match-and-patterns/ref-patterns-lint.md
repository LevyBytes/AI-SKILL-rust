# `clippy::ref_patterns` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.71.0.

Message: use of a ref pattern, e.g. Some(ref value)

## What it does

Checks for usages of the `ref` keyword.

## Why restrict this?

The `ref` keyword can be confusing for people unfamiliar with it, and often
it is more concise to use `&` instead.

## Example

```rust,no_run
let opt = Some(5);
if let Some(ref foo) = opt {}
```

Use instead:

```rust,no_run
let opt = Some(5);
if let Some(foo) = &opt {}
```

Source: [`ref_patterns.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ref_patterns.rs#L6).
