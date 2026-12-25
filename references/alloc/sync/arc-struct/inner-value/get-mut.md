# `Arc`: `get_mut`

```rust
pub fn get_mut(this: &mut Self) -> Option<&mut T>
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Stable since 1.4.0.

Returns a mutable reference into the given `Arc`, if there are
no other `Arc` or [`Weak`](../../weak-struct/weak-struct.md) pointers to the same allocation.

Returns [`None`](../../../../core/option/option-enum/option-enum.md) otherwise, because it is not safe to
mutate a shared value.

See also [`make_mut`](make-mut.md), which will [`clone`](../../../../core/clone/clone-trait/clone-and-clone-from.md)
the inner value when there are other `Arc` pointers.

## Examples

```rust
use std::sync::Arc;

let mut x = Arc::new(3);
*Arc::get_mut(&mut x).unwrap() = 4;
assert_eq!(*x, 4);

let _y = Arc::clone(&x);
assert!(Arc::get_mut(&mut x).is_none());
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L2790).
