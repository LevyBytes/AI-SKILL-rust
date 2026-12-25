# `clippy::needless_character_iteration` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.81.0.

Message: is_ascii() called on a char iterator

## What it does

Checks if an iterator is used to check if a string is ascii.

## Why is this bad?

The `str` type already implements the `is_ascii` method.

## Example

```rust,no_run
"foo".chars().all(|c| c.is_ascii());
```

Use instead:

```rust,no_run
"foo".is_ascii();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2609).
