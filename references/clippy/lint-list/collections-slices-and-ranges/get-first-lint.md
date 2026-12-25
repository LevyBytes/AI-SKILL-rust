# `clippy::get_first` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.63.0.

Message: Using `x.get(0)` when `x.first()` or `x.front()` is simpler

## What it does

Checks for usage of `x.get(0)` instead of
`x.first()` or `x.front()`.

## Why is this bad?

Using `x.first()` for `Vec`s and slices or `x.front()`
for `VecDeque`s is easier to read and has the same result.

## Example

```rust,no_run
let x = vec![2, 3, 5];
let first_element = x.get(0);
```

Use instead:

```rust,no_run
let x = vec![2, 3, 5];
let first_element = x.first();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L963).
