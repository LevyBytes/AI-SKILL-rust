# `Box`: default values with `Default`

## `Default` for `Box<T>`

```rust
impl<T: Default> Default for Box<T> {
    fn default() -> Self;
}
```

Stable since 1.0.0.

Creates a `Box<T>`, with the `Default` value for `T`.

## `Default` for `Box<[T]>`

```rust
impl<T> Default for Box<[T]> {
    fn default() -> Self;
}
```

Stable since 1.0.0.

Creates an empty `[T]` inside a `Box`.

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L2082).
