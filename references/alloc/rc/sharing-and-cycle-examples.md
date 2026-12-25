# `std::rc`: sharing an owner with `Rc` and breaking a cycle with `Weak` and `RefCell`

## Examples

Consider a scenario where a set of `Gadget`s are owned by a given `Owner`.
We want to have our `Gadget`s point to their `Owner`. We can't do this with
unique ownership, because more than one gadget may belong to the same
`Owner`. [`Rc`](rc-struct/rc-struct.md) allows us to share an `Owner` between multiple `Gadget`s,
and have the `Owner` remain allocated as long as any `Gadget` points at it.

The full example is in [sharing-and-cycle-examples-example.rs](../../../assets/alloc/sharing-and-cycle-examples-example.rs), 49 lines.

If our requirements change, and we also need to be able to traverse from
`Owner` to `Gadget`, we will run into problems. An [`Rc`](rc-struct/rc-struct.md) pointer from `Owner`
to `Gadget` introduces a cycle. This means that their
reference counts can never reach 0, and the allocation will never be destroyed:
a memory leak. In order to get around this, we can use [`Weak`](weak-struct/weak-struct.md)
pointers.

Rust actually makes it somewhat difficult to produce this loop in the first
place. In order to end up with two values that point at each other, one of
them needs to be mutable. This is difficult because [`Rc`](rc-struct/rc-struct.md) enforces
memory safety by only giving out shared references to the value it wraps,
and these don't allow direct mutation. We need to wrap the part of the
value we wish to mutate in a [`RefCell`](../../core/cell/ref-cell-struct/ref-cell-struct.md), which provides *interior
mutability*: a method to achieve mutability through a shared reference.
[`RefCell`](../../core/cell/ref-cell-struct/ref-cell-struct.md) enforces Rust's borrowing rules at runtime.

The full example is in [sharing-and-cycle-examples-example-two.rs](../../../assets/alloc/sharing-and-cycle-examples-example-two.rs), 70 lines.

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs).
