# `Arc`: counting pointers with `strong_count` and `weak_count`

## `weak_count`

```rust
#[must_use]
pub fn weak_count(this: &Self) -> usize
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Stable since 1.15.0.

Gets the number of [`Weak`](../weak-struct/weak-struct.md) pointers to this allocation.

### Safety

This method by itself is safe, but using it correctly requires extra care.
Another thread can change the weak count at any time,
including potentially between calling this method and acting on the result.

### Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);
let _weak_five = Arc::downgrade(&five);

// This assertion is deterministic because we haven't shared
// the `Arc` or `Weak` between threads.
assert_eq!(1, Arc::weak_count(&five));
```

## `strong_count`

```rust
#[must_use]
pub fn strong_count(this: &Self) -> usize
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Stable since 1.15.0.

Gets the number of strong (`Arc`) pointers to this allocation.

### Safety

This method by itself is safe, but using it correctly requires extra care.
Another thread can change the strong count at any time,
including potentially between calling this method and acting on the result.

### Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);
let _also_five = Arc::clone(&five);

// This assertion is deterministic because we haven't shared
// the `Arc` between threads.
assert_eq!(2, Arc::strong_count(&five));
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L2102).
