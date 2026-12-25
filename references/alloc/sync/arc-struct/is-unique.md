# `Arc`: `is_unique`

```rust
pub fn is_unique(this: &Self) -> bool
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Nightly-only: `arc_is_unique`.

Determine whether this is the unique reference to the underlying data.

Returns `true` if there are no other `Arc` or [`Weak`](../weak-struct/weak-struct.md) pointers to the same allocation;
returns `false` otherwise.

If this function returns `true`, then is guaranteed to be safe to call [`get_mut_unchecked`](inner-value/get-mut-unchecked.md)
on this `Arc`, so long as no clones occur in between.

## Examples

```rust
#![feature(arc_is_unique)]

use std::sync::Arc;

let x = Arc::new(3);
assert!(Arc::is_unique(&x));

let y = Arc::clone(&x);
assert!(!Arc::is_unique(&x));
drop(y);

// Weak references also count, because they could be upgraded at any time.
let z = Arc::downgrade(&x);
assert!(!Arc::is_unique(&x));
```

## Pointer invalidation

This function will always return the same value as `Arc::get_mut(arc).is_some()`. However,
unlike that operation it does not produce any mutable references to the underlying data,
meaning no pointers to the data inside the `Arc` are invalidated by the call. Thus, the
following code is valid, even though it would be UB if it used `Arc::get_mut`:

```rust
#![feature(arc_is_unique)]

use std::sync::Arc;

let arc = Arc::new(5);
let pointer: *const i32 = &*arc;
assert!(Arc::is_unique(&arc));
assert_eq!(unsafe { *pointer }, 5);
```

## Atomic orderings

Concurrent drops to other `Arc` pointers to the same allocation will synchronize with this
call - that is, this call performs an `Acquire` operation on the underlying strong and weak
ref counts. This ensures that calling `get_mut_unchecked` is safe.

Note that this operation requires locking the weak ref count, so concurrent calls to
`downgrade` may spin-loop for a short period of time.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L2929).
