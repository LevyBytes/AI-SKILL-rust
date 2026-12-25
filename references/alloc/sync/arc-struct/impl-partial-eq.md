# `Arc`: equality with `PartialEq`

```rust
impl<T: ?Sized + PartialEq, A: Allocator> PartialEq for Arc<T, A> {
    fn eq(&self, other: &Arc<T, A>) -> bool;
    fn ne(&self, other: &Arc<T, A>) -> bool;
}
```

Stable since 1.0.0.

## `eq`

Equality for two `Arc`s.

Two `Arc`s are equal if their inner values are equal, even if they are
stored in different allocation.

If `T` also implements `Eq` (implying reflexivity of equality),
two `Arc`s that point to the same allocation are always equal.

### Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);

assert!(five == Arc::new(5));
```

## `ne`

Inequality for two `Arc`s.

Two `Arc`s are not equal if their inner values are not equal.

If `T` also implements `Eq` (implying reflexivity of equality),
two `Arc`s that point to the same value are always equal.

### Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);

assert!(five != Arc::new(6));
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L3725).
