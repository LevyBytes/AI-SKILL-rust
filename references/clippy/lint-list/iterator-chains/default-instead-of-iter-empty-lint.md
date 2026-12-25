# `clippy::default_instead_of_iter_empty` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.64.0.

Message: check `std::iter::Empty::default()` and replace with `std::iter::empty()`

## What it does

It checks for `std::iter::Empty::default()` and suggests replacing it with
`std::iter::empty()`.

## Why is this bad?

`std::iter::empty()` is the more idiomatic way.

## Example

```rust,no_run
let _ = std::iter::Empty::<usize>::default();
let iter: std::iter::Empty<usize> = std::iter::Empty::default();
```

Use instead:

```rust,no_run
let _ = std::iter::empty::<usize>();
let iter: std::iter::Empty<usize> = std::iter::empty();
```

Source: [`default_instead_of_iter_empty.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/default_instead_of_iter_empty.rs#L9).
