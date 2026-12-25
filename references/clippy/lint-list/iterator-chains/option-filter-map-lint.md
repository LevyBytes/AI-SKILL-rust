# `clippy::option_filter_map` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.53.0.

Message: filtering `Option` for `Some` then force-unwrapping, which can be one type-safe operation

## What it does

Checks for iterators of `Option`s using `.filter(Option::is_some).map(Option::unwrap)` that may
be replaced with a `.flatten()` call.

## Why is this bad?

`Option` is like a collection of 0-1 things, so `flatten`
automatically does this without suspicious-looking `unwrap` calls.

## Example

```rust,no_run
let _ = std::iter::empty::<Option<i32>>().filter(Option::is_some).map(Option::unwrap);
```

Use instead:

```rust,no_run
let _ = std::iter::empty::<Option<i32>>().flatten();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2936).
