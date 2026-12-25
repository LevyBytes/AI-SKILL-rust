# `Arc`: another owner with `Clone`

```rust
impl<T: ?Sized, A: AllocatorClone> Clone for Arc<T, A> {
    fn clone(&self) -> Arc<T, A>;
}
```

Stable since 1.0.0.

Makes a clone of the `Arc` pointer.

This creates another pointer to the same allocation, increasing the
strong reference count.

## Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);

let _ = Arc::clone(&five);
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L2504).
