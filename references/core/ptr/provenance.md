# `std::ptr`: pointer provenance

## Provenance

Pointers are not *simply* an "integer" or "address". For instance, it's uncontroversial
to say that a Use After Free is clearly Undefined Behavior, even if you "get lucky"
and the freed memory gets reallocated before your read/write (in fact this is the
worst-case scenario, UAFs would be much less concerning if this didn't happen!).
As another example, consider that [`wrapping_offset`](../primitive-types/pointer-type/arithmetic/wrapping-offset-and-wrapping-byte-offset-on-const.md#wrapping_offset) is documented to "remember"
the allocation that the original pointer points to, even if it is offset far
outside the memory range occupied by that allocation.
To rationalize claims like this, pointers need to somehow be *more* than just their addresses:
they must have **provenance**.

A pointer value in Rust semantically contains the following information:

* The **address** it points to, which can be represented by a `usize`.
* The **provenance** it has, defining the memory it has permission to access. Provenance can be
  absent, in which case the pointer does not have permission to access any memory.

The exact structure of provenance is not yet specified, but the permission defined by a
pointer's provenance have a *spatial* component, a *temporal* component, and a *mutability*
component:

* Spatial: The set of memory addresses that the pointer is allowed to access.
* Temporal: The timespan during which the pointer is allowed to access those memory addresses.
* Mutability: Whether the pointer may only access the memory for reads, or also access it for
  writes. Note that this can interact with the other components, e.g. a pointer might permit
  mutation only for a subset of addresses, or only for a subset of its maximal timespan.

When an [allocation](allocation.md#allocation) is created, it has a unique Original Pointer. For alloc
APIs this is literally the pointer the call returns, and for local variables and statics,
this is the name of the variable/static. (This is mildly overloading the term "pointer"
for the sake of brevity/exposition.)

The Original Pointer for an allocation has provenance that constrains the *spatial*
permissions of this pointer to the memory range of the allocation, and the *temporal*
permissions to the lifetime of the allocation. Provenance is implicitly inherited by all
pointers transitively derived from the Original Pointer through operations like [`offset`](../primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset),
borrowing, and pointer casts. Some operations may *shrink* the permissions of the derived
provenance, limiting how much memory it can access or how long it's valid for (i.e. borrowing a
subfield and subslicing can shrink the spatial component of provenance, and all borrowing can
shrink the temporal component of provenance). However, no operation can ever *grow* the
permissions of the derived provenance: even if you "know" there is a larger allocation, you
can't derive a pointer with a larger provenance. Similarly, you cannot "recombine" two
contiguous provenances back into one (i.e. with a `fn merge(&[T], &[T]) -> &[T]`).

A reference to a place always has provenance over at least the memory that place occupies.
A reference to a slice always has provenance over at least the range that slice describes.
Whether and when exactly the provenance of a reference gets "shrunk" to *exactly* fit
the memory it points to is not yet determined.

A *shared* reference only ever has provenance that permits reading from memory,
and never permits writes, except inside [`UnsafeCell`](../cell/unsafe-cell-struct/unsafe-cell-struct.md).

Provenance can affect whether a program has undefined behavior:

* It is undefined behavior to access memory through a pointer that does not have provenance over
  that memory. Note that a pointer "at the end" of its provenance is not actually outside its
  provenance, it just has 0 bytes it can load/store. Zero-sized accesses do not require any
  provenance since they access an empty range of memory.

* It is undefined behavior to [`offset`](../primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset) a pointer across a memory range that is not contained
  in the allocation it is derived from, or to [`offset_from`](../primitive-types/pointer-type/arithmetic/offset-from-on-const-pointers.md) two pointers not derived
  from the same allocation. Provenance is used to say what exactly "derived from" even
  means: the lineage of a pointer is traced back to the Original Pointer it descends from, and
  that identifies the relevant allocation. In particular, it's always UB to offset a
  pointer derived from something that is now deallocated, except if the offset is 0.

But it *is* still sound to:

* Create a pointer without provenance from just an address (see [`without_provenance`](without-provenance.md#without_provenance)). Such a
  pointer cannot be used for memory accesses (except for zero-sized accesses). This can still be
  useful for sentinel values like `null` *or* to represent a tagged pointer that will never be
  dereferenceable. In general, it is always sound for an integer to pretend to be a pointer "for
  fun" as long as you don't use operations on it which require it to be valid (non-zero-sized
  offset, read, write, etc).

* Forge an allocation of size zero at any sufficiently aligned non-null address.
  i.e. the usual "ZSTs are fake, do what you want" rules apply.

* [`wrapping_offset`](../primitive-types/pointer-type/arithmetic/wrapping-offset-and-wrapping-byte-offset-on-const.md#wrapping_offset) a pointer outside its provenance. This includes pointers
  which have "no" provenance. In particular, this makes it sound to do pointer tagging tricks.

* Compare arbitrary pointers by address. Pointer comparison ignores provenance and addresses
  *are* just integers, so there is always a coherent answer, even if the pointers are dangling
  or from different provenances. Note that if you get "lucky" and notice that a pointer at the
  end of one allocation is the "same" address as the start of another allocation,
  anything you do with that fact is *probably* going to be gibberish. The scope of that
  gibberish is kept under control by the fact that the two pointers *still* aren't allowed to
  access the other's allocation (bytes), because they still have different provenance.

Note that the full definition of provenance in Rust is not decided yet, as this interacts
with the as-yet undecided [aliasing](../../unsafe-rust/ownership/aliasing/references-and-aliasing.md) rules.

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs).
