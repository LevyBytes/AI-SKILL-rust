# `clippy::into_iter_on_ref` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.32.0.

Message: using `.into_iter()` on a reference

## What it does

Checks for `into_iter` calls on references which should be replaced by `iter`
or `iter_mut`.

## Why is this bad?

Readability. Calling `into_iter` on a reference will not move out its
content into the resulting iterator, which is confusing. It is better just call `iter` or
`iter_mut` directly.

## Example

```rust,no_run
# let vec = vec![3, 4, 5];
(&vec).into_iter();
```

Use instead:

```rust,no_run
# let vec = vec![3, 4, 5];
(&vec).iter();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1139).
