# `std::sync::UniqueArc` struct

`std::sync::UniqueArc`, also `alloc::sync::UniqueArc`.

```rust
pub struct UniqueArc<T: ?Sized, A: Allocator = Global> { /* private fields */ }
```

Nightly-only: `unique_rc_arc`.

A uniquely owned [`Arc`](../arc-struct/arc-struct.md).

This represents an `Arc` that is known to be uniquely owned -- that is, have exactly one strong
reference. Multiple weak pointers can be created, but attempts to upgrade those to strong
references will fail unless the `UniqueArc` they point to has been converted into a regular `Arc`.

Because it is uniquely owned, the contents of a `UniqueArc` can be freely mutated. A common
use case is to have an object be mutable during its initialization phase but then have it become
immutable and converted to a normal `Arc`.

This can be used as a flexible way to create cyclic data structures, as in the example below.

```rust
#![feature(unique_rc_arc)]
use std::sync::{Arc, Weak, UniqueArc};

struct Gadget {
    me: Weak<Gadget>,
}

fn create_gadget() -> Option<Arc<Gadget>> {
    let mut rc = UniqueArc::new(Gadget {
        me: Weak::new(),
    });
    rc.me = UniqueArc::downgrade(&rc);
    Some(UniqueArc::into_arc(rc))
}

create_gadget().unwrap();
```

An advantage of using `UniqueArc` over [`Arc::new_cyclic`](../arc-struct/construction/new-cyclic.md) to build cyclic data structures is that
[`Arc::new_cyclic`](../arc-struct/construction/new-cyclic.md)'s `data_fn` parameter cannot be async or return a [`Result`](../../../core/result/result-enum/result-enum.md). As shown in the
previous example, `UniqueArc` allows for more flexibility in the construction of cyclic data,
including fallible or async constructors.

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4542).
