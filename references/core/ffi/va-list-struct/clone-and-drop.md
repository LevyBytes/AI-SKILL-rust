# `VaList`: `Clone` and `Drop` implementations

## `Clone` for `VaList<'f>`

```rust
impl<'f> Clone for VaList<'f> {
    fn clone(&self) -> Self;
}
```

Stable since 1.99.0; const is nightly-only: `const_c_variadic`.

Clone the [`VaList`](va-list-struct.md), producing a second independent cursor into the variable argument list.

Corresponds to `va_copy` in C.

## `Drop` for `VaList<'f>`

```rust
impl<'f> Drop for VaList<'f> {
    fn drop(&mut self);
}
```

Stable since 1.99.0; const is nightly-only: `const_c_variadic`.

Drop the [`VaList`](va-list-struct.md).

Corresponds to `va_end` in C.

Source: [`va_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/va_list.rs#L244).
