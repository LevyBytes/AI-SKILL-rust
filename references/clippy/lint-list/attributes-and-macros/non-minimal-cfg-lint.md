# `clippy::non_minimal_cfg` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.71.0.

Message: ensure that all `cfg(any())` and `cfg(all())` have more than one condition

## What it does

Checks for `any` and `all` combinators in `cfg` with only one condition.

## Why is this bad?

If there is only one condition, no need to wrap it into `any` or `all` combinators.

## Example

```rust,no_run
#[cfg(any(unix))]
pub struct Bar;
```

Use instead:

```rust,no_run
#[cfg(unix)]
pub struct Bar;
```

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L307).
