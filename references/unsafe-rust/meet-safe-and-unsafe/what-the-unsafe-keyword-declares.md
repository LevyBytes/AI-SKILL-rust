# How Safe and Unsafe Interact: What the `unsafe` keyword declares

What's the relationship between Safe Rust and Unsafe Rust? How do they
interact?

The separation between Safe Rust and Unsafe Rust is controlled with the
`unsafe` keyword, which acts as an interface from one to the other. This is
why we can say Safe Rust is a safe language: all the unsafe parts are kept
exclusively behind the `unsafe` boundary. If you wish, you can even toss
`#![forbid(unsafe_code)]` into your code base to statically guarantee that
you're only writing Safe Rust.

The `unsafe` keyword has two uses: to declare the existence of contracts the
compiler can't check, and to declare that a programmer has checked that these
contracts have been upheld.

You can use `unsafe` to indicate the existence of unchecked contracts on
_functions_ and _trait declarations_. On functions, `unsafe` means that
users of the function must check that function's documentation to ensure
they are using it in a way that maintains the contracts the function
requires. On trait declarations, `unsafe` means that implementors of the
trait must check the trait documentation to ensure their implementation
maintains the contracts the trait requires.

You can use `unsafe` on a block to declare that all unsafe actions performed
within are verified to uphold the contracts of those operations. For instance,
the index passed to [`slice::get_unchecked`](../../core/primitive-types/slice-type/element-access/get-unchecked-and-get-unchecked-mut.md#get_unchecked) is in-bounds.

You can use `unsafe` on a trait implementation to declare that the implementation
upholds the trait's contract. For instance, that a type implementing [`Send`](../../core/marker/send-trait.md) is
really safe to move to another thread.

The standard library has a number of unsafe functions, including:

* [`slice::get_unchecked`](../../core/primitive-types/slice-type/element-access/get-unchecked-and-get-unchecked-mut.md#get_unchecked), which performs unchecked indexing,
  allowing memory safety to be freely violated.
* [`mem::transmute`](../../core/intrinsics/transmute/transmute-function.md) reinterprets some value as having a given type,
  bypassing type safety in arbitrary ways (see [conversions](../type-conversions/type-conversions.md) for details).
* Every raw pointer to a sized type has an [`offset`](../../core/primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset) method that
  invokes Undefined Behavior if the passed offset is not ["in bounds"](../../core/primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset).
* All FFI (Foreign Function Interface) functions are `unsafe` to call because the
  other language can do arbitrary operations that the Rust compiler can't check.

As of Rust 1.29.2, the standard library defines the following unsafe traits
(there are others, but they are not stabilized yet and some of them may never
be):

* [`Send`](../../core/marker/send-trait.md) is a marker trait (a trait with no API) that promises implementors
  are safe to send (move) to another thread.
* [`Sync`](../../core/marker/sync-trait.md) is a marker trait that promises threads can safely share implementors
  through a shared reference.
* [`GlobalAlloc`](../../core/alloc/global-alloc-trait/global-alloc-trait.md) allows customizing the memory allocator of the whole program.

Much of the Rust standard library also uses Unsafe Rust internally. These
implementations have generally been rigorously manually checked, so the Safe Rust
interfaces built on top of these implementations can be assumed to be safe.

The need for all of this separation boils down to a single fundamental property
of Safe Rust, the *soundness property*:

**No matter what, Safe Rust clients can't cause Undefined Behavior.**

The design of the safe/unsafe split means that there is an asymmetric trust
relationship between Safe and Unsafe Rust. Safe Rust inherently has to
trust that any Unsafe Rust it touches has been written correctly.
On the other hand, Unsafe Rust cannot trust Safe Rust without care. It can
trust Safe Rust it is a client of, but it cannot trust Safe Rust chosen or
supplied by its clients.

As an example, Rust has the [`PartialOrd`](../../core/cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md) and [`Ord`](../../core/cmp/ord-trait/ord-trait-and-corollaries.md) traits to differentiate
between types which can "just" be compared, and those that provide a "total"
ordering (which basically means that comparison behaves reasonably).

[`BTreeMap`](../../alloc/collections/btree-map/btree-map-struct/btree-map-struct.md) doesn't really make sense for partially-ordered types, and so it
requires that its keys implement `Ord`. However, `BTreeMap` has Unsafe Rust code
inside of its implementation. Because it would be unacceptable for a sloppy `Ord`
implementation (which is Safe to write) to cause Undefined Behavior, the Unsafe
code in BTreeMap must be written to be robust against `Ord` implementations which
aren't actually total - even though that's the whole point of requiring `Ord`.

Source: [`safe-unsafe-meaning`](https://doc.rust-lang.org/1.100.1/nomicon/safe-unsafe-meaning.html).
