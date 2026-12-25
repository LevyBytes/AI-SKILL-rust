# `clippy::cast_sign_loss` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: casts from signed types to unsigned types, e.g., `x as u32` where `x: i32`

## What it does

Checks for casts from a signed to an unsigned numeric
type. In this case, negative values wrap around to large positive values,
which can be quite surprising in practice. However, since the cast works as
defined, this lint is `Allow` by default.

## Why is this bad?

Possibly surprising results. You can activate this lint
as a one-time check to see where numeric wrapping can arise.

## Example

```rust,no_run
let y: i8 = -1;
y as u64; // will return 18446744073709551615
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L394).
