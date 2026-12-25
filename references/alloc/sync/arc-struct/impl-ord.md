# `Arc`: total ordering with `Ord`

```rust
impl<T: ?Sized + Ord, A: Allocator> Ord for Arc<T, A> {
    fn cmp(&self, other: &Arc<T, A>) -> Ordering;
}
```

Stable since 1.0.0.

Comparison for two `Arc`s.

The two are compared by calling `cmp()` on their inner values.

## Examples

```rust
use std::sync::Arc;
use std::cmp::Ordering;

let five = Arc::new(5);

assert_eq!(Ordering::Less, five.cmp(&Arc::new(6)));
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L3859).
