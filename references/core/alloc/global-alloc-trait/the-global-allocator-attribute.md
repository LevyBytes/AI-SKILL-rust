# `GlobalAlloc`: the `#[global_allocator]` attribute

## The `#[global_allocator]` attribute

As the example above demonstrates, the `#[global_allocator]` attribute can be used to register a
concrete `static` of a type that implements this trait to become *the* global allocator
for the current program. That global allocator can be invoked via the functions [`alloc`](../../../alloc/allocation/alloc-function.md),
[`alloc_zeroed`](../../../alloc/allocation/alloc-zeroed-function.md), [`dealloc`](../../../alloc/allocation/dealloc-function.md), [`realloc`](../../../alloc/allocation/realloc-function.md)). Note, however, that invoking those functions is
*not* equivalent to directly invoking the underlying methods on the declared global allocator!
Users of the global allocator cannot assume anything about what the allocator does (even if they know which allocator is being used),
and implementors of the allocator cannot assume anything about what the program does (even if they know how the allocator is being used).
Both can only assume the documented requirements for the respective other party of this contract.
This means:

- Allocation functions may non-deterministically entirely skip the underlying allocator, e.g. if the
  compiler can show that this allocation can be replaced by a stack variable. The compiler may
  also merge multiple allocation operations into one, as long as it can also adjust all
  corresponding deallocation operations accordingly.
- An allocation created by invoking [`alloc`](../../../alloc/allocation/alloc-function.md), [`alloc_zeroed`](../../../alloc/allocation/alloc-zeroed-function.md), or [`realloc`](../../../alloc/allocation/realloc-function.md) has exactly the
  size and minimum alignment defined by `layout`, even if the underlying allocator makes
  stronger promises.
- An allocation created by invoking [`alloc`](../../../alloc/allocation/alloc-function.md), [`alloc_zeroed`](../../../alloc/allocation/alloc-zeroed-function.md), or [`realloc`](../../../alloc/allocation/realloc-function.md) can only be
  freed by invoking [`dealloc`](../../../alloc/allocation/dealloc-function.md) or [`realloc`](../../../alloc/allocation/realloc-function.md). In particular, passing a pointer to such an
  allocation directly to the underlying method on [`GlobalAlloc`](global-alloc-trait.md) is not permitted. Until one of
  those functions is called, it is undefined behavior to access the memory that backs this
  allocation with any pointer not derived from the return value of this function (e.g., with
  internal pointers the allocator might keep around).
- The pointer passed to [`dealloc`](../../../alloc/allocation/dealloc-function.md) or [`realloc`](../../../alloc/allocation/realloc-function.md) must have been obtained by invoking [`alloc`](../../../alloc/allocation/alloc-function.md),
  [`alloc_zeroed`](../../../alloc/allocation/alloc-zeroed-function.md), or [`realloc`](../../../alloc/allocation/realloc-function.md). In particular, passing a pointer returned by the underlying
  methods on [`GlobalAlloc`](global-alloc-trait.md) is not permitted.
- [`alloc`](../../../alloc/allocation/alloc-function.md) de-initializes the contents of the allocation before handing it to the user. So even
  if you control the underlying allocator and know that it explicitly initialized this memory,
  you cannot rely on it being initialized. For a [`realloc`](../../../alloc/allocation/realloc-function.md) that grows an allocation, this
  applies to the newly allocated part.
- [`dealloc`](../../../alloc/allocation/dealloc-function.md) de-initializes the contents of the allocation before handing it to the allocator.
  So even if you know that the program previously initialized that memory, the allocator cannot
  rely on it being initialized. For a [`realloc`](../../../alloc/allocation/realloc-function.md) that shrinks an allocation, this applies to
  the part being removed.

The first point means that you cannot rely on global allocations actually happening, even if
there are explicit global allocations in the source. The optimizer may detect unused global
allocations that it can either eliminate entirely or move to the stack and thus never invoke the
global allocator. The optimizer may further assume that allocation is infallible, so code that
used to fail due to allocator failures may now suddenly work because the optimizer worked around
the need for an allocation. More concretely, the following code example is unsound, irrespective
of whether your custom allocator allows counting how many allocations have happened.

```rust,ignore
drop(Box::new(42));
let number_of_heap_allocs = /* call private allocator API */;
unsafe { std::hint::assert_unchecked(number_of_heap_allocs > 0); }
```

Note that the optimizations mentioned above are not the only
optimization that can be applied. You may generally not rely on global allocations
happening if they can be removed without changing program behavior.
Whether allocations happen or not is not part of the program behavior, even if it
could be detected via an allocator that tracks allocations by printing or otherwise
having side effects.

Source: [`global.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/global.rs#L189).
