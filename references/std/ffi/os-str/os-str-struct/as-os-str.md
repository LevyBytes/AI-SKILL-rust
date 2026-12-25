# `OsStr`: `as_os_str`

```rust
pub const fn as_os_str(&self) -> &OsStr
```

`impl OsStr`. Nightly-only: `str_as_str`.

Returns the same string as a string slice `&OsStr`.

This method is redundant when used directly on `&OsStr`, but
it helps dereferencing other string-like types to string slices,
for example references to `Box<OsStr>` or `Arc<OsStr>`.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1343).
