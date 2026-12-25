# `pointer`: `Default` is a null pointer

## `Default` for `*const T`

```rust
impl<T: ?Sized + Thin> Default for *const T {
    fn default() -> Self;
}
```

Stable since 1.88.0.

Returns the default value of [`null()`](../../ptr/null-and-null-mut.md#null).

## `Default` for `*mut T`

```rust
impl<T: ?Sized + Thin> Default for *mut T {
    fn default() -> Self;
}
```

Stable since 1.88.0.

Returns the default value of [`null_mut()`](../../ptr/null-and-null-mut.md#null_mut).

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L1671), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
