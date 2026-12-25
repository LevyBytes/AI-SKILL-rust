# `clippy::map_clone` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `iterator.map(|x| x.clone())`, or dereferencing closures for `Copy` types

## What it does

Checks for usage of `map(|x| x.clone())` or
dereferencing closures for `Copy` types, on `Iterator` or `Option`,
and suggests `cloned()` or `copied()` instead

## Why is this bad?

Readability, this can be written more concisely

## Example

```rust,no_run
let x = vec![42, 43];
let y = x.iter();
let z = y.map(|i| *i);
```

The correct use would be:

```rust,no_run
let x = vec![42, 43];
let y = x.iter();
let z = y.cloned();
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2210).
