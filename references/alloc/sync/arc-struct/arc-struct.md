# `std::sync::Arc` struct: overview and examples with threads

## `std::sync::Arc` struct

```rust
pub struct Arc<T: ?Sized, A: Allocator = Global> { /* private fields */ }
```

`std::sync::Arc`, also `alloc::sync::Arc`.

Stable since 1.0.0.

A thread-safe reference-counting pointer. 'Arc' stands for 'Atomically
Reference Counted'.

The type `Arc<T>` provides shared ownership of a value of type `T`,
allocated in the heap. Invoking [`clone`](../../../core/clone/clone-trait/clone-and-clone-from.md) on `Arc` produces
a new `Arc` instance, which points to the same allocation on the heap as the
source `Arc`, while increasing a reference count. When the last `Arc`
pointer to a given allocation is destroyed, the value stored in that allocation (often
referred to as "inner value") is also dropped.

Shared references in Rust disallow mutation by default, and `Arc` is no
exception: you cannot generally obtain a mutable reference to something
inside an `Arc`. If you do need to mutate through an `Arc`, you have several options:

1. Use interior mutability with synchronization primitives like [`Mutex`](../../../std/sync/poison/mutex-struct/mutex-struct-and-examples.md),
   [`RwLock`](../../../std/sync/poison/rw-lock-struct/rw-lock-struct.md), or one of the [`Atomic`](../../../core/sync/atomic/atomic-module.md) types.

2. Use clone-on-write semantics with [`Arc::make_mut`](inner-value/make-mut.md) which provides efficient mutation
   without requiring interior mutability. This approach clones the data only when
   needed (when there are multiple references) and can be more efficient when mutations
   are infrequent.

3. Use [`Arc::get_mut`](inner-value/get-mut.md) when you know your `Arc` is not shared (has a reference count of 1),
   which provides direct mutable access to the inner value without any cloning.

```rust
use std::sync::Arc;

let mut data = Arc::new(vec![1, 2, 3]);

// This will clone the vector only if there are other references to it
Arc::make_mut(&mut data).push(4);

assert_eq!(*data, vec![1, 2, 3, 4]);
```

**Note**: This type is only available on platforms that support atomic
loads and stores of pointers, which includes all platforms that support
the `std` crate but not all those which only support [`alloc`](../../alloc-crate.md).
This may be detected at compile time using `#[cfg(target_has_atomic = "ptr")]`.

## Examples

Sharing some immutable data between threads:

```rust
use std::sync::Arc;
use std::thread;

let five = Arc::new(5);

for _ in 0..10 {
    let five = Arc::clone(&five);

    thread::spawn(move || {
        println!("{five:?}");
    });
}
```

Sharing a mutable [`AtomicUsize`](../../../core/sync/atomic/atomic-isize-and-atomic-usize.md):

```rust
use std::sync::Arc;
use std::sync::atomic::{AtomicUsize, Ordering};
use std::thread;

let val = Arc::new(AtomicUsize::new(5));

for _ in 0..10 {
    let val = Arc::clone(&val);

    thread::spawn(move || {
        let v = val.fetch_add(1, Ordering::Relaxed);
        println!("{v:?}");
    });
}
```

See the [`rc` documentation](../../rc/sharing-and-cycle-examples.md#examples) for more examples of reference
counting in general.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L274).
