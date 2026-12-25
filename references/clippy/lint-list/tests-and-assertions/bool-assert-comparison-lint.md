# `clippy::bool_assert_comparison` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.53.0.

Message: Using a boolean as comparison value in an assert_\* macro when there is no need

## What it does

This lint warns about boolean comparisons in assert-like macros.

## Why is this bad?

It is shorter to use the equivalent.

## Example

```rust,no_run
assert_eq!("a".is_empty(), false);
assert_ne!("a".is_empty(), true);
```

Use instead:

```rust,no_run
assert!(!"a".is_empty());
```

Source: [`bool_assert_comparison.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/bool_assert_comparison.rs#L14).
