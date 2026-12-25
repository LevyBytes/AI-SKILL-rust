# `CStr`: `as_c_str`

```rust
pub const fn as_c_str(&self) -> &CStr
```

`impl CStr`. Nightly-only: `str_as_str`.

Returns the same string as a string slice `&CStr`.

This method is redundant when used directly on `&CStr`, but
it helps dereferencing other string-like types to string slices,
for example references to `Box<CStr>` or `Arc<CStr>`.

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L673).
