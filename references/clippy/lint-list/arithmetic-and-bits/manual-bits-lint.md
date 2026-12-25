# `clippy::manual_bits` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.60.0.

Message: manual implementation of `size_of::<T>() * 8` can be simplified with `T::BITS`

## What it does

Checks for usage of `size_of::<T>() * 8` when
`T::BITS` is available.

## Why is this bad?

Can be written as the shorter `T::BITS`.

## Example

```rust,no_run
size_of::<usize>() * 8;
```

Use instead:

```rust,no_run
usize::BITS as usize;
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_bits.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_bits.rs#L14).
