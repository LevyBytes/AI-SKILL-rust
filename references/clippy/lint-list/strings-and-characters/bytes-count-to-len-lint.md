# `clippy::bytes_count_to_len` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.62.0.

Message: Using `bytes().count()` when `len()` performs the same functionality

## What it does

It checks for `str::bytes().count()` and suggests replacing it with
`str::len()`.

## Why is this bad?

`str::bytes().count()` is longer and may not be as performant as using
`str::len()`.

## Example

```rust,no_run
"hello".bytes().count();
String::from("hello").bytes().count();
```

Use instead:

```rust,no_run
"hello".len();
String::from("hello").len();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L243).
