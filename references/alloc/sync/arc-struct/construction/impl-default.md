# `Arc`: default values with `Default`

## `Default` for `Arc<T>`

```rust
impl<T: Default> Default for Arc<T> {
    fn default() -> Arc<T>;
}
```

Stable since 1.0.0.

Creates a new `Arc<T>`, with the `Default` value for `T`.

### Examples

```rust
use std::sync::Arc;

let x: Arc<i32> = Default::default();
assert_eq!(*x, 0);
```

## `Default` for `Arc<str>`

```rust
impl Default for Arc<str> {
    fn default() -> Self;
}
```

Stable since 1.80.0.

Creates an empty str inside an Arc

This may or may not share an allocation with other Arcs.

## `Default` for `Arc<CStr>`

```rust
impl Default for Arc<CStr> {
    fn default() -> Self;
}
```

Stable since 1.80.0.

Creates an empty CStr inside an Arc

This may or may not share an allocation with other Arcs.

## `Default` for `Arc<[T]>`

```rust
impl<T> Default for Arc<[T]> {
    fn default() -> Self;
}
```

Stable since 1.80.0.

Creates an empty `[T]` inside an Arc

This may or may not share an allocation with other Arcs.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L3904).
