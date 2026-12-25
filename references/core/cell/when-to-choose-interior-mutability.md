# `std::cell`: when to choose interior mutability

## When to choose interior mutability

The more common inherited mutability, where one must have unique access to mutate a value, is
one of the key language elements that enables Rust to reason strongly about pointer aliasing,
statically preventing crash bugs. Because of that, inherited mutability is preferred, and
interior mutability is something of a last resort. Since cell types enable mutation where it
would otherwise be disallowed though, there are occasions when interior mutability might be
appropriate, or even *must* be used, e.g.

* Introducing mutability 'inside' of something immutable
* Implementation details of logically-immutable methods.
* Mutating implementations of [`Clone`](../clone/clone-trait/clone-trait-and-additional-implementors.md).

### Introducing mutability 'inside' of something immutable

Many shared smart pointer types, including [`Rc<T>`](../../alloc/rc/rc-struct/rc-struct.md) and [`Arc<T>`](../../alloc/sync/arc-struct/arc-struct.md), provide containers that can
be cloned and shared between multiple parties. Because the contained values may be
multiply-aliased, they can only be borrowed with `&`, not `&mut`. Without cells it would be
impossible to mutate data inside of these smart pointers at all.

It's very common then to put a `RefCell<T>` inside shared pointer types to reintroduce
mutability:

```rust
use std::cell::{RefCell, RefMut};
use std::collections::HashMap;
use std::rc::Rc;

fn main() {
    let shared_map: Rc<RefCell<_>> = Rc::new(RefCell::new(HashMap::new()));
    // Create a new block to limit the scope of the dynamic borrow
    {
        let mut map: RefMut<'_, _> = shared_map.borrow_mut();
        map.insert("africa", 92388);
        map.insert("kyoto", 11837);
        map.insert("piccadilly", 11826);
        map.insert("marbles", 38);
    }

    // Note that if we had not let the previous borrow of the cache fall out
    // of scope then the subsequent borrow would cause a dynamic thread panic.
    // This is the major hazard of using `RefCell`.
    let total: i32 = shared_map.borrow().values().sum();
    println!("{total}");
}
```

Note that this example uses `Rc<T>` and not `Arc<T>`. `RefCell<T>`s are for single-threaded
scenarios. Consider using [`RwLock<T>`](../../std/sync/poison/rw-lock-struct/rw-lock-struct.md) or [`Mutex<T>`](../../std/sync/poison/mutex-struct/mutex-struct-and-examples.md) if you need shared mutability in a
multi-threaded situation.

### Implementation details of logically-immutable methods

Occasionally it may be desirable not to expose in an API that there is mutation happening
"under the hood". This may be because logically the operation is immutable, but e.g., caching
forces the implementation to perform mutation; or because you must employ mutation to implement
a trait method that was originally defined to take `&self`.

```rust
# #![allow(dead_code)]
use std::cell::OnceCell;

struct Graph {
    edges: Vec<(i32, i32)>,
    span_tree_cache: OnceCell<Vec<(i32, i32)>>
}

impl Graph {
    fn minimum_spanning_tree(&self) -> Vec<(i32, i32)> {
        self.span_tree_cache
            .get_or_init(|| self.calc_span_tree())
            .clone()
    }

    fn calc_span_tree(&self) -> Vec<(i32, i32)> {
        // Expensive computation goes here
        vec![]
    }
}
```

### Mutating implementations of `Clone`

This is simply a special - but common - case of the previous: hiding mutability for operations
that appear to be immutable. The [`clone`](../clone/clone-trait/clone-and-clone-from.md#clone) method is expected to not change the
source value, and is declared to take `&self`, not `&mut self`. Therefore, any mutation that
happens in the `clone` method must use cell types. For example, [`Rc<T>`](../../alloc/rc/rc-struct/rc-struct.md) maintains its
reference counts within a `Cell<T>`.

The full example is in [when-to-choose-interior-mutability-example.rs](../../../assets/core/when-to-choose-interior-mutability-example.rs), 50 lines.

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs).
