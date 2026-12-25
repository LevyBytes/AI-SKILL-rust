# `Arc`: `From` into `Arc<[u8]>`, `Waker` and `RawWaker`

## `From<Arc<str>>` for `Arc<[u8]>`

```rust
impl From<Arc<str>> for Arc<[u8]> {
    fn from(rc: Arc<str>) -> Self;
}
```

Stable since 1.62.0.

Converts an atomically reference-counted string slice into a byte slice.

### Example

```rust
# use std::sync::Arc;
let string: Arc<str> = Arc::from("eggplant");
let bytes: Arc<[u8]> = Arc::from(string);
assert_eq!("eggplant".as_bytes(), bytes.as_ref());
```

## `From<Arc<W>>` for `Waker`

```rust
impl<W: Wake + Send + Sync + 'static> From<Arc<W>> for Waker {
    fn from(waker: Arc<W>) -> Waker;
}
```

Stable since 1.51.0.

Use a [`Wake`](../../../task/wake-trait.md)-able type as a `Waker`.

No heap allocations or atomic operations are used for this conversion.

## `From<Arc<W>>` for `RawWaker`

```rust
impl<W: Wake + Send + Sync + 'static> From<Arc<W>> for RawWaker {
    fn from(waker: Arc<W>) -> RawWaker;
}
```

Stable since 1.51.0.

Use a `Wake`-able type as a `RawWaker`.

No heap allocations or atomic operations are used for this conversion.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4256), [`task.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/task.rs).
