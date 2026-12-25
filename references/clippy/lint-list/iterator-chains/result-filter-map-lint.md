# `clippy::result_filter_map` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.77.0.

Message: filtering `Result` for `Ok` then force-unwrapping, which can be one type-safe operation

## What it does

Checks for iterators of `Result`s using `.filter(Result::is_ok).map(Result::unwrap)` that may
be replaced with a `.flatten()` call.

## Why is this bad?

`Result` implements `IntoIterator<Item = T>`. This means that `Result` can be flattened
automatically without suspicious-looking `unwrap` calls.

## Example

```rust,no_run
let _ = std::iter::empty::<Result<i32, ()>>().filter(Result::is_ok).map(Result::unwrap);
```

Use instead:

```rust,no_run
let _ = std::iter::empty::<Result<i32, ()>>().flatten();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3392).
