# `clippy::zero_ptr` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `0 as *{const, mut} T`

## What it does

Catch casts from `0` to some pointer type

## Why is this bad?

This generally means `null` and is better expressed as
{`std`, `core`}`::ptr::`{`null`, `null_mut`}.

## Example

```rust,no_run
let a = 0 as *const u32;
```

Use instead:

```rust,no_run
let a = std::ptr::null::<u32>();
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L825).
