# `clippy::needless_as_bytes` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.84.0.

Message: detect useless calls to `as_bytes()`

## What it does

It detects useless calls to `str::as_bytes()` before calling `len()` or `is_empty()`.

## Why is this bad?

The `len()` and `is_empty()` methods are also directly available on strings, and they
return identical results. In particular, `len()` on a string returns the number of
bytes.

## Example

```rust
let len = "some string".as_bytes().len();
let b = "some string".as_bytes().is_empty();
```

Use instead:

```rust
let len = "some string".len();
let b = "some string".is_empty();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2584).
