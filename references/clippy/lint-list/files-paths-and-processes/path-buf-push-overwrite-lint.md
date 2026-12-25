# `clippy::path_buf_push_overwrite` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.36.0.

Message: calling `push` with file system root on `PathBuf` can overwrite it

## What it does

* Checks for [push](../../../std/path/path-buf-struct/push.md)
calls on `PathBuf` that can cause overwrites.

## Why is this bad?

Calling `push` with a root path at the start can overwrite the
previous defined path.

## Example

```rust,no_run
use std::path::PathBuf;

let mut x = PathBuf::from("/foo");
x.push("/bar");
assert_eq!(x, PathBuf::from("/bar"));
```

Could be written:

```rust,no_run
use std::path::PathBuf;

let mut x = PathBuf::from("/foo");
x.push("bar");
assert_eq!(x, PathBuf::from("/foo/bar"));
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3080).
