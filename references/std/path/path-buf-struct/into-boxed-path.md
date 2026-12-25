# `PathBuf`: `into_boxed_path`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_boxed_path(self) -> Box<Path>
```

`impl PathBuf`. Stable since 1.20.0.

Converts this `PathBuf` into a [boxed](../../../alloc/boxed/box-struct/box-struct.md) [`Path`](../path-struct/path-struct.md).

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1822).
