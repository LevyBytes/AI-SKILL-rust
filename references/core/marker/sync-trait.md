# `std::marker::Sync` trait

```rust
pub unsafe auto trait Sync
```

`std::marker::Sync`, also `core::marker::Sync`. Stable since 1.0.0.

Types for which it is safe to share references between threads.

This trait is automatically implemented when the compiler determines
it's appropriate.

The precise definition is: a type `T` is `Sync` if and only if `&T` is
[`Send`](send-trait.md). In other words, if there is no possibility of
[undefined behavior](../../language/unsafety/behavior-considered-undefined.md) (including data races) when passing
`&T` references between threads.

As one would expect, primitive types like [`u8`](../primitive-types/integer-types/unsigned-types.md) and [`f64`](../primitive-types/float-types/f64-type.md)
are all `Sync`, and so are simple aggregate types containing them,
like tuples, structs and enums. More examples of basic `Sync`
types include "immutable" types like `&T`, and those with simple
inherited mutability, such as [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md), [`Vec<T>`](../../alloc/vec/vec-struct/vec-struct.md) and
most other collection types. (Generic parameters need to be `Sync`
for their container to be `Sync`.)

A somewhat surprising consequence of the definition is that `&mut T`
is `Sync` (if `T` is `Sync`) even though it seems like that might
provide unsynchronized mutation. The trick is that a mutable
reference behind a shared reference (that is, `& &mut T`)
becomes read-only, as if it were a `& &T`. Hence there is no risk
of a data race.

A shorter overview of how `Sync` and [`Send`](send-trait.md) relate to referencing:

* `&T` is [`Send`](send-trait.md) if and only if `T` is `Sync`
* `&mut T` is [`Send`](send-trait.md) if and only if `T` is [`Send`](send-trait.md)
* `&T` and `&mut T` are `Sync` if and only if `T` is `Sync`

Types that are not `Sync` are those that have "interior
mutability" in a non-thread-safe form, such as [`Cell`](../cell/cell-struct/cell-struct.md)
and [`RefCell`](../cell/ref-cell-struct/ref-cell-struct.md). These types allow for mutation of
their contents even through an immutable, shared reference. For
example the `set` method on [`Cell<T>`](../cell/cell-struct/cell-struct.md) takes `&self`, so it requires
only a shared reference [`&Cell<T>`](../cell/cell-struct/cell-struct.md). The method performs no
synchronization, thus [`Cell`](../cell/cell-struct/cell-struct.md) cannot be `Sync`.

Another example of a non-`Sync` type is the reference-counting
pointer [`Rc`](../../alloc/rc/rc-struct/rc-struct.md). Given any reference [`&Rc<T>`](../../alloc/rc/rc-struct/rc-struct.md), you can clone
a new [`Rc<T>`](../../alloc/rc/rc-struct/rc-struct.md), modifying the reference counts in a non-atomic way.

For cases when one does need thread-safe interior mutability,
Rust provides [atomic data types](../sync/atomic/atomic-module.md), as well as explicit locking via
[`sync::Mutex`](../../std/sync/poison/mutex-struct/mutex-struct-and-examples.md) and [`sync::RwLock`](../../std/sync/poison/rw-lock-struct/rw-lock-struct.md). These types
ensure that any mutation cannot cause data races, hence the types
are `Sync`. Likewise, [`sync::Arc`](../../alloc/sync/arc-struct/arc-struct.md) provides a thread-safe
analogue of [`Rc`](../../alloc/rc/rc-struct/rc-struct.md).

Any types with interior mutability must also use the
[`cell::UnsafeCell`](../cell/unsafe-cell-struct/unsafe-cell-struct.md) wrapper around the value(s) which
can be mutated through a shared reference. Failing to doing this is
[undefined behavior](../../language/unsafety/behavior-considered-undefined.md). For example, [`transmute`](../intrinsics/transmute/transmute-function.md)-ing
from `&T` to `&mut T` is invalid.

See [the Nomicon](../../unsafe-rust/concurrency/send-and-sync.md) for more details about `Sync`.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L657).
