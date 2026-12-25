# `CString`: `Debug` output

```rust
impl Debug for CString
```

Stable since 1.0.0.

Delegates to the [`CStr`](../../../core/ffi/cstr-struct/cstr-struct.md) implementation of [`fmt::Debug`](../../../core/fmt/debug-trait/debug-trait.md),
showing invalid UTF-8 as hex escapes.

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L734).
