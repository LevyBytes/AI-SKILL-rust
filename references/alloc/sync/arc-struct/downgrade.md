# `Arc`: `downgrade`

```rust
#[must_use = "this returns a new `Weak` pointer, without modifying the original `Arc`"]
pub fn downgrade(this: &Self) -> Weak<T, A>
where
    A: AllocatorClone,
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Stable since 1.4.0.

Creates a new [`Weak`](../weak-struct/weak-struct.md) pointer to this allocation.

## Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);

let weak_five = Arc::downgrade(&five);
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L2041).
