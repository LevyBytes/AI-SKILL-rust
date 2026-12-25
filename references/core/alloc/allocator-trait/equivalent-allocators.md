# `Allocator`: equivalent allocators

## Equivalent allocators

Multiple allocator values can sometimes be interchangeable with each other.
When this is the case, we refer to those allocators as being *equivalent* to
each other.

Users of allocators may assume the following are true of equivalent allocators,
and implementors must ensure these rules are upheld:

* An allocator is equivalent to itself. (Equivalence is reflexive.)
* If an allocator is equivalent to a second allocator, then
  the second allocator is also equivalent to the first. (Equivalence is symmetric.)
* If an allocator is equivalent to a second allocator, and
  the second allocator is equivalent to a third allocator, then
  the first allocator is also equivalent to the third allocator.
  (Equivalence is transitive.)
* Moving, subtyping, unsize-coercing, or trait-upcasting an allocator does not change
  what the allocator is equivalent to.
* Copying or cloning an allocator creates an equivalent one, should the
  [`AllocatorClone`](../allocator-clone-trait.md) trait be implemented.

Additionally, implementors of `Allocator` may specify additional equivalences
between allocators. It is the responsibility of such implementors to make sure
that equivalent allocators have "compatible" `Allocator` implementations.
In particular, the standard library specifies the following equivalences:

* A reference to an allocator (either `&` or `&mut`) is equivalent to
  the allocator being referenced.
* A `Box`, `Rc`, or `Arc` containing an allocator is equivalent to
  the allocator inside.
* All `Global` allocator instances are equivalent with each other.
* All `System` allocator instances are equivalent with each other.

Source: [`alloc`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/mod.rs#L198).
