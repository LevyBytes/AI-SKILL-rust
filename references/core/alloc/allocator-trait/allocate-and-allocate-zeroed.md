# `Allocator`: `allocate` and `allocate_zeroed`

## `allocate`

```rust
fn allocate(&self, layout: Layout) -> Result<NonNull<[u8]>, AllocError>
```

Required. Stable since 1.100.0; const is nightly-only: `const_heap`.

Attempts to allocate a block of memory.

On success, returns a [`NonNull<[u8]>`](../../ptr/non-null-struct/non-null-struct.md) meeting the size and alignment
guarantees of `layout`. The returned block may have a larger size than specified
by `layout.size()`, and may or may not have its contents initialized.

It is recommended that overallocating as per the above is only performed if doing so
is cheap; there is no guarantee that the caller is able to take advantage of the
returned excess. Implementors are free to e.g. provide an alternate method to query
available excess if doing so is expensive and should be left to the caller.

Note that the returned block of memory is considered [*currently allocated*](allocated-invalidated-and-fitting-blocks.md#currently-allocated-memory)
with this allocator (and equivalent allocators).
Therefore, it is the responsibility of implementors of `Allocator` to make sure that
this block of memory remains valid until it is [*invalidated*](allocated-invalidated-and-fitting-blocks.md#invalidating-memory-blocks).

### Errors

Returning `Err` indicates that either memory is exhausted or `layout` does not meet
allocator's size or alignment constraints.

[Memory exhaustion should return `Err` rather than abort](shrink.md#errors).

[Aborting on an allocation error with `handle_alloc_error`](shrink.md#errors).

## `allocate_zeroed`

```rust
fn allocate_zeroed(&self, layout: Layout) -> Result<NonNull<[u8]>, AllocError>
```

Provided. Stable since 1.100.0; const is nightly-only: `const_heap`.

Behaves like `allocate`, but also ensures that the returned memory is zero-initialized.

### Errors

Returning `Err` indicates that either memory is exhausted or `layout` does not meet
allocator's size or alignment constraints.

[Memory exhaustion should return `Err` rather than abort](shrink.md#errors).

[Aborting on an allocation error with `handle_alloc_error`](shrink.md#errors).

Source: [`alloc`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/mod.rs#L232).
