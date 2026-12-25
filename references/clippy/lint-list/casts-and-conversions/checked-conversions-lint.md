# `clippy::checked_conversions` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.37.0.

Message: `try_from` could replace manual bounds checking when casting

## What it does

Checks for explicit bounds checking when casting.

## Why is this bad?

Reduces the readability of statements & is error prone.

## Example

```rust,no_run
# let foo: u32 = 5;
foo <= i32::MAX as u32;
```

Use instead:

```rust,no_run
# let foo = 1;
# #[allow(unused)]
i32::try_from(foo).is_ok();
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`checked_conversions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/checked_conversions.rs#L11).
