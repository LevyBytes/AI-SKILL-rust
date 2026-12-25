# `clippy::pathbuf_init_then_push` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.82.0.

Message: `push` immediately after `PathBuf` creation

## What it does

Checks for calls to `push` immediately after creating a new `PathBuf`.

## Why is this bad?

Multiple `.join()` calls are usually easier to read than multiple `.push`
calls across multiple statements. It might also be possible to use
`PathBuf::from` instead.

## Known problems

`.join()` introduces an implicit `clone()`. `PathBuf::from` can alternatively be
used when the `PathBuf` is newly constructed. This will avoid the implicit clone.

## Example

```rust
# use std::path::PathBuf;
let mut path_buf = PathBuf::new();
path_buf.push("foo");
```

Use instead:

```rust
# use std::path::PathBuf;
let path_buf = PathBuf::from("foo");
// or
let path_buf = PathBuf::new().join("foo");
```

Source: [`pathbuf_init_then_push.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/pathbuf_init_then_push.rs#L12).
