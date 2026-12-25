# `std::rc` module

Module `std::rc`, also `alloc::rc`.

Stable since 1.0.0.

Single-threaded reference-counting pointers. 'Rc' stands for 'Reference
Counted'.

The type [`Rc<T>`](rc-struct/rc-struct.md) provides shared ownership of a value of type `T`,
allocated in the heap. Invoking [`clone`](../../core/clone/clone-trait/clone-and-clone-from.md) on [`Rc`](rc-struct/rc-struct.md) produces a new
pointer to the same allocation in the heap. When the last [`Rc`](rc-struct/rc-struct.md) pointer to a
given allocation is destroyed, the value stored in that allocation (often
referred to as "inner value") is also dropped.

Shared references in Rust disallow mutation by default, and [`Rc`](rc-struct/rc-struct.md)
is no exception: you cannot generally obtain a mutable reference to
something inside an [`Rc`](rc-struct/rc-struct.md). If you need mutability, put a [`Cell`](../../core/cell/cell-struct/cell-struct.md)
or [`RefCell`](../../core/cell/ref-cell-struct/ref-cell-struct.md) inside the [`Rc`](rc-struct/rc-struct.md); see [an example of mutability
inside an `Rc`](../../core/cell/when-to-choose-interior-mutability.md#introducing-mutability-inside-of-something-immutable).

[`Rc`](rc-struct/rc-struct.md) uses non-atomic reference counting. This means that overhead is very
low, but an [`Rc`](rc-struct/rc-struct.md) cannot be sent between threads, and consequently [`Rc`](rc-struct/rc-struct.md)
does not implement [`Send`](../../core/marker/send-trait.md). As a result, the Rust compiler
will check *at compile time* that you are not sending [`Rc`](rc-struct/rc-struct.md)s between
threads. If you need multi-threaded, atomic reference counting, use
[`sync::Arc`](../sync/arc-struct/arc-struct.md).

The [`downgrade`](rc-struct/downgrade.md) method can be used to create a non-owning
[`Weak`](weak-struct/weak-struct.md) pointer. A [`Weak`](weak-struct/weak-struct.md) pointer can be [`upgrade`](weak-struct/upgrade.md)d
to an [`Rc`](rc-struct/rc-struct.md), but this will return [`None`](../../core/option/option-enum/option-enum.md) if the value stored in the allocation has
already been dropped. In other words, `Weak` pointers do not keep the value
inside the allocation alive; however, they *do* keep the allocation
(the backing store for the inner value) alive.

A cycle between [`Rc`](rc-struct/rc-struct.md) pointers will never be deallocated. For this reason,
[`Weak`](weak-struct/weak-struct.md) is used to break cycles. For example, a tree could have strong
[`Rc`](rc-struct/rc-struct.md) pointers from parent nodes to children, and [`Weak`](weak-struct/weak-struct.md) pointers from
children back to their parents.

`Rc<T>` automatically dereferences to `T` (via the [`Deref`](../../core/ops/deref-trait/deref-trait-and-example.md) trait),
so you can call `T`'s methods on a value of type [`Rc<T>`](rc-struct/rc-struct.md). To avoid name
clashes with `T`'s methods, the methods of [`Rc<T>`](rc-struct/rc-struct.md) itself are associated
functions, called using [fully qualified syntax](../../book/advanced-features/advanced-traits/two-traits-and-a-type-with-the-same-method-name.md):

```rust
use std::rc::Rc;

let my_rc = Rc::new(());
let my_weak = Rc::downgrade(&my_rc);
```

`Rc<T>`'s implementations of traits like `Clone` may also be called using
fully qualified syntax. Some people prefer to use fully qualified syntax,
while others prefer using method-call syntax.

```rust
use std::rc::Rc;

let rc = Rc::new(());
// Method-call syntax
let rc2 = rc.clone();
// Fully qualified syntax
let rc3 = Rc::clone(&rc);
```

[`Weak<T>`](weak-struct/weak-struct.md) does not auto-dereference to `T`, because the inner value may have
already been dropped.

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs).
