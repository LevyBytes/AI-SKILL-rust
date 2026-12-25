# `std::rc::UniqueRc` struct

`std::rc::UniqueRc`, also `alloc::rc::UniqueRc`.

```rust
pub struct UniqueRc<T: ?Sized, A: Allocator = Global> { /* private fields */ }
```

Nightly-only: `unique_rc_arc`.

A uniquely owned [`Rc`](../rc-struct/rc-struct.md).

This represents an `Rc` that is known to be uniquely owned -- that is, have exactly one strong
reference. Multiple weak pointers can be created, but attempts to upgrade those to strong
references will fail unless the `UniqueRc` they point to has been converted into a regular `Rc`.

Because they are uniquely owned, the contents of a `UniqueRc` can be freely mutated. A common
use case is to have an object be mutable during its initialization phase but then have it become
immutable and converted to a normal `Rc`.

This can be used as a flexible way to create cyclic data structures, as in the example below.

```rust
#![feature(unique_rc_arc)]
use std::rc::{Rc, Weak, UniqueRc};

struct Gadget {
    #[allow(dead_code)]
    me: Weak<Gadget>,
}

fn create_gadget() -> Option<Rc<Gadget>> {
    let mut rc = UniqueRc::new(Gadget {
        me: Weak::new(),
    });
    rc.me = UniqueRc::downgrade(&rc);
    Some(UniqueRc::into_rc(rc))
}

create_gadget().unwrap();
```

An advantage of using `UniqueRc` over [`Rc::new_cyclic`](../rc-struct/construction/new-cyclic.md) to build cyclic data structures is that
[`Rc::new_cyclic`](../rc-struct/construction/new-cyclic.md)'s `data_fn` parameter cannot be async or return a [`Result`](../../../core/result/result-enum/result-enum.md). As shown in the
previous example, `UniqueRc` allows for more flexibility in the construction of cyclic data,
including fallible or async constructors.

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L4039).
