# `std::fs::Dir`: `create_dir`

```rust
pub fn create_dir<P: AsRef<Path>>(&self, path: P) -> Result<()>
```

`impl Dir`. Nightly-only: `dirfd`.

Attempts to create a directory relative to this directory.

This function interprets `path` relative to the directory provided by `self`. To create a directory
relative to the current working directory, or at an absolute path, see
[`fs::create_dir`](../create-dir-and-create-dir-all.md#create_dir).

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1786).
