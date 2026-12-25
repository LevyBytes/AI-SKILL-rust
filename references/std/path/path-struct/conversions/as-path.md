# `Path`: `as_path`

```rust
pub const fn as_path(&self) -> &Path
```

`impl Path`. Nightly-only: `str_as_str`.

Returns the same path as `&Path`.

This method is redundant when used directly on `&Path`, but
it helps dereferencing other `PathBuf`-like types to `Path`s,
for example references to `Box<Path>` or `Arc<Path>`.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L3317).
