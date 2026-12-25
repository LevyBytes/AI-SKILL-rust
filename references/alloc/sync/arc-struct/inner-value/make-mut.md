# `Arc`: `make_mut`

```rust
pub fn make_mut(this: &mut Self) -> &mut T
```

`impl<T: ?Sized + CloneToUninit, A: AllocatorClone> Arc<T, A>`. Stable since 1.4.0.

Makes a mutable reference into the given `Arc`.

If there are other `Arc` pointers to the same allocation, then `make_mut` will
[`clone`](../../../../core/clone/clone-trait/clone-and-clone-from.md) the inner value to a new allocation to ensure unique ownership.  This is also
referred to as clone-on-write.

However, if there are no other `Arc` pointers to this allocation, but some [`Weak`](../../weak-struct/weak-struct.md)
pointers, then the [`Weak`](../../weak-struct/weak-struct.md) pointers will be dissociated and the inner value will not
be cloned.

See also [`get_mut`](get-mut.md), which will fail rather than cloning the inner value
or dissociating [`Weak`](../../weak-struct/weak-struct.md) pointers.

## Examples

```rust
use std::sync::Arc;

let mut data = Arc::new(5);

*Arc::make_mut(&mut data) += 1;         // Won't clone anything
let mut other_data = Arc::clone(&data); // Won't clone inner data
*Arc::make_mut(&mut data) += 1;         // Clones inner data
*Arc::make_mut(&mut data) += 1;         // Won't clone anything
*Arc::make_mut(&mut other_data) *= 2;   // Won't clone anything

// Now `data` and `other_data` point to different allocations.
assert_eq!(*data, 8);
assert_eq!(*other_data, 12);
```

[`Weak`](../../weak-struct/weak-struct.md) pointers will be dissociated:

```rust
use std::sync::Arc;

let mut data = Arc::new(75);
let weak = Arc::downgrade(&data);

assert!(75 == *data);
assert!(75 == *weak.upgrade().unwrap());

*Arc::make_mut(&mut data) += 1;

assert!(76 == *data);
assert!(weak.upgrade().is_none());
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L2645).
