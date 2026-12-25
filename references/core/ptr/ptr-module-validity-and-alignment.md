# `std::ptr` module: valid and aligned pointers

## `std::ptr` module

Module `std::ptr`, also `core::ptr`.

Stable since 1.0.0.

Manually manage memory through raw pointers.

*[See also the pointer primitive types](../primitive-types/pointer-type/pointer-type.md).*

## Safety

Many functions in this module take raw pointers as arguments and read from or write to them. For
this to be safe, these pointers must be *valid* for the given access. Whether a pointer is valid
depends on the operation it is used for (read or write), and the extent of the memory that is
accessed (i.e., how many bytes are read/written) -- it makes no sense to ask "is this pointer
valid"; one has to ask "is this pointer valid for a given access". Most functions use `*mut T`
and `*const T` to access only a single value, in which case the documentation omits the size and
implicitly assumes it to be `size_of::<T>()` bytes.

The precise rules for validity are not determined yet. The guarantees that are
provided at this point are very minimal:

* A [null](null-and-null-mut.md#null) pointer is *never* valid for reads/writes.
* For memory accesses of [size zero](../../unsafe-rust/data-layout/zero-sized-types-zsts.md#zero-sized-types-zsts), *every* non-null pointer is valid for reads/writes.
  The following points are only concerned with non-zero-sized accesses.
* For a pointer to be valid for reads/writes, it is necessary, but not always sufficient, that
  the pointer be *dereferenceable*. The [provenance](provenance.md#provenance) of the pointer is used to determine which
  [allocation](allocation.md#allocation) it is derived from; a pointer is dereferenceable if the memory range of the given
  size starting at the pointer is entirely contained within the bounds of that allocation. Note
  that in Rust, every (stack-allocated) variable is considered a separate allocation.
* All accesses performed by functions in this module are *non-atomic* in the sense
  of [atomic operations](../sync/atomic/atomic-module.md) used to synchronize between threads. This means it is
  undefined behavior to perform two concurrent accesses to the same location from different
  threads unless both accesses only read from memory.
* The result of casting a reference to a pointer is valid for reads/writes for as long as the
  underlying allocation is live and no reference (just raw pointers) is used to
  access the same memory. That is, reference and pointer accesses cannot be
  interleaved.

These axioms, along with careful use of [`offset`](../primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset) for pointer arithmetic,
are enough to correctly implement many useful things in unsafe code. Stronger guarantees
will be provided eventually, as the [aliasing](../../unsafe-rust/ownership/aliasing/references-and-aliasing.md) rules are being determined. For more
information, see the [book](../../book/advanced-features/unsafe-rust/creating-raw-pointers-in-safe-code.md) as well as the section in the reference devoted
to [undefined behavior](../../language/unsafety/behavior-considered-undefined.md).

Note that some operations such as [`read`](read-function.md) and [`write`](write-function.md) do allow null pointers if
the total size of the access is zero. However, other operations internally convert pointers into
references. Therefore, the general notion of "valid for reads/writes" excludes null pointers,
and the specific operations that permit null pointers mention that as an exception. Furthermore,
[`read_volatile`](read-volatile-function.md) and [`write_volatile`](write-volatile-function.md) can be used in even more situations; see their
documentation for details.

We say that a pointer is "dangling" if it is not valid for any non-zero-sized accesses. This
means out-of-bounds pointers, pointers to freed memory, null pointers, and pointers created with
[`NonNull::dangling`](non-null-struct/dangling.md) are all dangling.

## Alignment

Valid raw pointers as defined above are not necessarily properly aligned (where
"proper" alignment is defined by the pointee type, i.e., `*const T` must be
aligned to `align_of::<T>()`). However, most functions require their
arguments to be properly aligned, and will explicitly state
this requirement in their documentation. Notable exceptions to this are
[`read_unaligned`](read-unaligned-function.md) and [`write_unaligned`](write-unaligned-function.md).

When a function requires proper alignment, it does so even if the access
has size 0, i.e., even if memory is not actually touched. Consider using
[`NonNull::dangling`](non-null-struct/dangling.md) in such cases.

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs).
