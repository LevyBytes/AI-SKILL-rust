# `GlobalAlloc`: `alloc` and `alloc_zeroed`

## `alloc`

```rust
unsafe fn alloc(&self, layout: Layout) -> *mut u8
```

Required. Stable since 1.28.0.

Allocates memory as described by the given `layout`.

Returns a pointer to newly-allocated memory,
or null to indicate allocation failure.

### Safety

`layout` must have non-zero size. Attempting to allocate for a zero-sized `layout` will
result in undefined behavior.

(Extension subtraits might provide more specific bounds on
behavior, e.g., guarantee a sentinel address or a null pointer
in response to a zero-size allocation request.)

The allocated block of memory may or may not be initialized.

### Errors

Returning a null pointer indicates that either memory is exhausted
or `layout` does not meet this allocator's size or alignment constraints.

Implementations are encouraged to return null on memory
exhaustion rather than aborting, but this is not
a strict requirement. (Specifically: it is *legal* to
implement this trait atop an underlying native allocation
library that aborts on memory exhaustion.)

Clients wishing to abort computation in response to an
allocation error are encouraged to call the [`handle_alloc_error`](../../../alloc/allocation/handle-alloc-error-function.md) function,
rather than directly invoking `panic!` or similar (but note that both may unwind).

## `alloc_zeroed`

```rust
unsafe fn alloc_zeroed(&self, layout: Layout) -> *mut u8
```

Provided. Stable since 1.28.0.

Behaves like `alloc`, but also ensures that the contents
are set to zero before being returned.

### Safety

The caller has to ensure that `layout` has non-zero size. Like `alloc`
zero sized `layout` will result in undefined behavior.
However the allocated block of memory is guaranteed to be initialized.

### Errors

Returning a null pointer indicates that either memory is exhausted
or `layout` does not meet allocator's size or alignment constraints,
just as in `alloc`.

[Aborting on an allocation error with `handle_alloc_error`](../allocator-trait/shrink.md#errors).

Source: [`global.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/global.rs#L223).
