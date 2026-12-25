# `clippy::bytes_nth` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.52.0.

Message: replace `.bytes().nth()` with `.as_bytes().get()`

## What it does

Checks for the use of `.bytes().nth()`.

## Why is this bad?

`.as_bytes().get()` is more efficient and more
readable.

## Example

```rust,no_run
"Hello".bytes().nth(3);
```

Use instead:

```rust,no_run
"Hello".as_bytes().get(3);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L268).
