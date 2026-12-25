# `CString` implementations of `Default`

```rust
impl Default for CString {
    fn default() -> CString;
}
```

Stable since 1.10.0.

Creates an empty `CString`.

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L752).
