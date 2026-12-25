# `std::ptr`: what an allocation is

## Allocation

An *allocation* is a subset of program memory which is addressable
from Rust, and within which pointer arithmetic is possible. Examples of
allocations include heap allocations, stack-allocated variables,
statics, and consts. The safety preconditions of some Rust operations -
such as `offset` and field projections (`expr.field`) - are defined in
terms of the allocations on which they operate.

An allocation has a base address, a size, and a set of memory
addresses. It is possible for an allocation to have zero size, but
such an allocation will still have a base address. The base address
of an allocation is not necessarily unique. While it is currently the
case that an allocation always has a set of memory addresses which is
fully contiguous (i.e., has no "holes"), there is no guarantee that this
will not change in the future.

An allocation can be either mutable (the common case) or *read-only*.
Read-only allocations are implicitly introduced by the compiler for `static` items without
interior mutability and for `const` items. Writing or creating a mutable reference to a
read-only allocation is undefined behavior, and most atomic operations are not supported
for read-only allocations either (see [here](../sync/atomic/atomic-accesses-to-read-only-memory.md#atomic-accesses-to-read-only-memory) for exceptions).
Additionally, some target-specific intrinsics are not supported on read-only
allocations even if their memory write is masked off, such as [`_mm_maskmoveu_si128`](../arch/x86/sse2/load-and-store/maskmoveu-si128.md).

Allocations must behave like "normal" memory: in particular, reads must not have
side-effects, and writes must become visible to other threads using the usual synchronization
primitives.
Allocations must support all atomic operations that are available for the target (as
determined by the `target_has_atomic*` set of cfg flags).
Read-only allocations only have to support the operations [permitted there](../sync/atomic/atomic-accesses-to-read-only-memory.md#atomic-accesses-to-read-only-memory).
The precise instructions used for atomic operations are generally not guaranteed, so portable
software should place all Rust allocations in memory regions that support all atomic
instructions.

For any allocation with `base` address, `size`, and a set of
`addresses`, the following are guaranteed:

- For all addresses `a` in `addresses`, `a` is in the range `base .. (base + size)` (note that this requires `a < base + size`, not `a <= base + size`)
- `base` is not equal to [`null()`](null-and-null-mut.md#null) (i.e., the address with the numerical
  value 0)
- `base + size <= usize::MAX`
- `size <= isize::MAX`

As a consequence of these guarantees, given any address `a` within the set
of addresses of an allocation:

- It is guaranteed that `a - base` does not overflow `isize`
- It is guaranteed that `a - base` is non-negative
- It is guaranteed that, given `o = a - base` (i.e., the offset of `a` within
  the allocation), `base + o` will not wrap around the address space (in
  other words, will not overflow `usize`)

Allocations typically have a fixed size that cannot change. However, allocations created by
directly invoking page table operations of the operating system, e.g. via `mmap`, are allowed to
grow by adding more pages to them at the end. Adding more pages before the beginning, or
unmapping parts of an allocation (i.e., shrinking it or punching holes into it), is currently
not supported. Allocations created via "compiler-recognized" operations, such as `std::alloc`
methods or `libc::malloc`, can never change their size, even if they use `mmap` under the hood.

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs).
