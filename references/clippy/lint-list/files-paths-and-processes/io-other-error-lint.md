# `clippy::io_other_error` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.87.0.

Message: calling `std::io::Error::new(std::io::ErrorKind::Other, _)`

This lint warns on calling `io::Error::new(..)` with a kind of
`io::ErrorKind::Other`.

## Why is this bad?

Since Rust 1.74, there's the `io::Error::other(_)` shortcut.

## Example

```rust,no_run
use std::io;
let _ = io::Error::new(io::ErrorKind::Other, "bad".to_string());
```

Use instead:

```rust,no_run
let _ = std::io::Error::other("bad".to_string());
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1166).
