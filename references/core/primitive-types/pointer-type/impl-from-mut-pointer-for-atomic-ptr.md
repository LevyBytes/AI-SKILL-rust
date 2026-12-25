# `pointer`: `From<*mut T>` for `AtomicPtr<T>`

```rust
impl<T> From<*mut T> for AtomicPtr<T> {
    fn from(p: *mut T) -> Self;
}
```

Stable since 1.23.0; const is nightly-only: `const_convert`.

Converts a `*mut T` into an `AtomicPtr<T>`.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2778).
