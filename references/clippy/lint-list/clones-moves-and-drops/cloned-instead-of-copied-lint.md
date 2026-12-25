# `clippy::cloned_instead_of_copied` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.53.0.

Message: used `cloned` where `copied` could be used instead

## What it does

Checks for usage of `cloned()` on an `Iterator` or `Option` where
`copied()` could be used instead.

## Why is this bad?

`copied()` is better because it guarantees that the type being cloned
implements `Copy`.

## Example

```rust,no_run
[1, 2, 3].iter().cloned();
```

Use instead:

```rust,no_run
[1, 2, 3].iter().copied();
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L471).
