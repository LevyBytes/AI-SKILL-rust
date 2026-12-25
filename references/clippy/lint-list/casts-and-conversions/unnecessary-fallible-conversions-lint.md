# `clippy::unnecessary_fallible_conversions` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.75.0.

Message: calling the `try_from` and `try_into` trait methods when `From`/`Into` is implemented

## What it does

Checks for calls to `TryInto::try_into` and `TryFrom::try_from` when their infallible counterparts
could be used.

## Why is this bad?

In those cases, the `TryInto` and `TryFrom` trait implementation is a blanket impl that forwards
to `Into` or `From`, which always succeeds.
The returned `Result<_, !>` requires error handling to get the contained value
even though the conversion can never fail.

## Example

```rust
let _: Result<i64, _> = 1i32.try_into();
let _: Result<i64, _> = <_>::try_from(1i32);
```

Use `from`/`into` instead:

```rust
let _: i64 = 1i32.into();
let _: i64 = <_>::from(1i32);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4236).
