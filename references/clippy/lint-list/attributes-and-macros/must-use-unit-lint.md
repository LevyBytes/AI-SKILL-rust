# `clippy::must_use_unit` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.40.0.

Message: `#[must_use]` attribute on a unit-returning function / method

## What it does

Checks for a `#[must_use]` attribute on
unit-returning functions and methods.

## Why is this bad?

Unit values are useless. The attribute is likely
a remnant of a refactoring that removed the return type.

## Examples

```rust,no_run
#[must_use]
fn useless() { }
```

Source: [`functions/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/functions/mod.rs#L176).
