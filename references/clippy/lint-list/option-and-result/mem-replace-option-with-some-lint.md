# `clippy::mem_replace_option_with_some` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.87.0.

Message: replacing an `Option` with `Some` instead of `replace()`

## What it does

Checks for `mem::replace()` on an `Option` with `Some(…)`.

## Why is this bad?

`Option` already has the method `replace()` for
taking its current value (Some(…) or None) and replacing it with
`Some(…)`.

## Example

```rust,no_run
let mut an_option = Some(0);
let replaced = std::mem::replace(&mut an_option, Some(1));
```

Is better expressed with:

```rust,no_run
let mut an_option = Some(0);
let taken = an_option.replace(1);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`mem_replace.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/mem_replace.rs#L44).
