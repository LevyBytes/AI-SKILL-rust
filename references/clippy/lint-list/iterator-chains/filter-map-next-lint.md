# `clippy::filter_map_next` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.36.0.

Message: using combination of `filter_map` and `next` which can usually be written as a single method call

## What it does

Checks for usage of `_.filter_map(_).next()`.

## Why is this bad?

Readability, this can be written more concisely as
`_.find_map(_)`.

## Example

```rust,no_run
 (0..3).filter_map(|x| if x == 2 { Some(x) } else { None }).next();
```

Can be written as

```rust,no_run
 (0..3).find_map(|x| if x == 2 { Some(x) } else { None });
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L830).
