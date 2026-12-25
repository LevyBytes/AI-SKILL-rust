# `clippy::unused_rounding` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.63.0.

Message: Uselessly rounding a whole number floating-point literal

## What it does

Detects cases where a whole-number literal float is being rounded, using
the `floor`, `ceil`, or `round` methods.

## Why is this bad?

This is unnecessary and confusing to the reader. Doing this is probably a mistake.

## Example

```rust,no_run
let x = 1f32.ceil();
```

Use instead:

```rust,no_run
let x = 1f32;
```

Source: [`unused_rounding.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unused_rounding.rs#L9).
