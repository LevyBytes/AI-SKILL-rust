# `Allocator`: currently allocated, invalidated and fitting memory blocks

## Currently allocated memory

Some of the methods require that a memory block is *currently allocated* by some specific allocator.
This means that:

* the starting address for that memory block was previously returned by
  the [`allocate`](allocate-and-allocate-zeroed.md#allocate), [`allocate_zeroed`](allocate-and-allocate-zeroed.md#allocate_zeroed), [`grow`](grow-and-grow-zeroed.md#grow), [`grow_zeroed`](grow-and-grow-zeroed.md#grow_zeroed), or [`shrink`](shrink.md) methods,
  called on an allocator that's equivalent to this specific allocator; and
* the memory block has not subsequently been [*invalidated*](#invalidating-memory-blocks).

## Invalidating memory blocks

A memory block that is currently allocated becomes *invalidated* when one
of the following happens:

* The memory block is deallocated. This occurs when the memory block
  is passed as an argument to a [`deallocate`](deallocate.md) call, or when it is passed
  as an argument to a [`grow`](grow-and-grow-zeroed.md#grow), [`grow_zeroed`](grow-and-grow-zeroed.md#grow_zeroed) or [`shrink`](shrink.md) call that returns `Ok`.
* For all (equivalent) allocators that this memory block is currently allocated by, at
  least one of the following has occurred:
  * The allocator's destructor runs.
  * The allocator is mutated through a public or otherwise untrusted API taking `&mut` access.
  * One of the borrow-checker lifetimes in the allocator's type expires.

Note that these conditions imply that a collection may ensure that
any specific currently allocated memory block won't be invalidated by:

* not deallocating that memory block,
* owning an allocator that memory block is allocated with, and
* not publicly exposing `&mut` access to that allocator.

Also note that safe public API of an allocator with `&` access is not
allowed to invalidate its memory blocks. Furthermore, unsafe public API
of an allocator with `&` access must document that they invalidate
memory blocks (e.g., by calling `deallocate`) if they do. Therefore,
a collection may safely expose `&` access to its allocator.

Also note that, even in cases where there are other "alive" allocators known
to be equivalent to a given collection's allocator, most collections still should
not publicly expose `&mut` access to their allocators. The fact that there are
other "alive" allocators would prevent this `&mut` access from invalidating
the collection's memory block, but public `&mut` access is still likely to
be unsound, since a user could replace the collection's allocator with
a non-equivalent allocator, causing the collection to deallocate its memory
with the wrong allocator.

## Memory fitting

Some of the methods require that a `layout` *fits* a memory block or vice versa. This means
that the following conditions must hold:

 * the memory block must be *currently allocated* by the allocator,
 * [`layout.align()`](../layout-struct/size-and-align.md#align) must be the same as the alignment of the layout used to allocate the block, and
 * [`layout.size()`](../layout-struct/size-and-align.md#size) must fall in the range `min ..= max`, where:
   - `min` is the size of the layout used to allocate the block, and
   - `max` is the actual size returned from [`allocate`](allocate-and-allocate-zeroed.md#allocate), [`allocate_zeroed`](allocate-and-allocate-zeroed.md#allocate_zeroed),
     [`grow`](grow-and-grow-zeroed.md#grow), [`grow_zeroed`](grow-and-grow-zeroed.md#grow_zeroed), or [`shrink`](shrink.md).

Source: [`alloc`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/mod.rs#L198).
