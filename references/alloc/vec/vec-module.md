# `std::vec` module: basic use and memory layout of `Vec`

Module `std::vec`, also `alloc::vec`. Stable since 1.0.0.

A contiguous growable array type with heap-allocated contents, written
`Vec<T>`.

Vectors have *O*(1) indexing, amortized *O*(1) push (to the end) and
*O*(1) pop (from the end).

Vectors ensure they never allocate more than `isize::MAX` bytes.

## Examples

You can explicitly create a [`Vec`](vec-struct/vec-struct.md) with [`Vec::new`](vec-struct/construction/new-and-default.md#new):

```rust
let v: Vec<i32> = Vec::new();
```

...or by using the [`vec!`](../vec-macro.md) macro:

```rust
let v: Vec<i32> = vec![];

let v = vec![1, 2, 3, 4, 5];

let v = vec![0; 10]; // ten zeroes
```

You can [`push`](vec-struct/adding-elements/push-and-push-mut.md#push) values onto the end of a vector (which will grow the vector
as needed):

```rust
let mut v = vec![1, 2];

v.push(3);
```

Popping values works in much the same way:

```rust
let mut v = vec![1, 2];

let two = v.pop();
```

Vectors also support indexing (through the [`Index`](../../core/ops/index-trait.md) and [`IndexMut`](../../core/ops/index-mut-trait.md) traits):

```rust
let mut v = vec![1, 2, 3];
let three = v[2];
v[1] = v[1] + 5;
```

## Memory layout

A [`Vec`](vec-struct/vec-struct.md) conceptually consists of a raw pointer `ptr` to the start of the allocation, a
length `len`, a capacity `cap`, and an allocator `alloc`.
While the exact fields and their order are not specified, a [`Vec`](vec-struct/vec-struct.md) can be converted to and
from these parts using [`Vec::into_raw_parts_with_allocator`](vec-struct/raw-parts/into-raw-parts-with-allocator-and-into-parts.md#into_raw_parts_with_allocator), [`Vec::from_raw_parts_in`](vec-struct/raw-parts/from-raw-parts-in.md),
[`Vec::into_raw_parts`](vec-struct/raw-parts/into-raw-parts-and-into-parts.md#into_raw_parts), and [`Vec::from_raw_parts`](vec-struct/raw-parts/from-raw-parts.md), as well as their [`NonNull`](../../core/ptr/non-null-struct/non-null-struct.md)-based
versions.

The parts of a [`Vec`](vec-struct/vec-struct.md) have the following invariants:

* If [`size_of::<T>()`](../../core/mem/size-of-function.md) and `cap` are non-zero, then:
  - `ptr` must point to the start of a memory block [*currently allocated*](../../core/alloc/allocator-trait/allocated-invalidated-and-fitting-blocks.md#currently-allocated-memory) via `alloc`.
  - [`Layout::array::<T>(cap)`](../../core/alloc/layout-struct/array-repeat-and-repeat-packed.md) must [*fit*](../../core/alloc/allocator-trait/allocated-invalidated-and-fitting-blocks.md#memory-fitting) the memory block of `ptr`. In particular,
    * `T` must have the same alignment as the [`Layout`](../../core/alloc/layout-struct/layout-struct.md) `ptr` was allocated with, and
    * `size_of::<T>() * cap` must be at least the size of the [`Layout`](../../core/alloc/layout-struct/layout-struct.md) `ptr` was
      allocated with, and at most the size of the allocation returned the allocator.
  - `size_of::<T>() * cap` must be at most [`isize::MAX`](../../core/primitive-types/integer-types/max.md#max).
    See the safety documentation of [`pointer::offset`](../../core/primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md).
* If [`size_of::<T>()`](../../core/mem/size-of-function.md) or `cap` is zero, then `ptr` must be any sufficiently aligned non-null pointer.

  NOTE: `ptr` will not be passed to the allocator for deallocation by the destructor of [`Vec`](vec-struct/vec-struct.md)
  in this case. Thus, it is unwise to use a pointer acquired from the allocator for this, as
  overallocated memory may end up being leaked. Use [`ptr::dangling`](../../core/ptr/dangling-and-dangling-mut.md) instead.
* The following must always be satisfied:
  - `len` needs to be less than or equal to `cap`.
  - At `ptr`, there are at least `len` valid values of type `T`, laid out contiguously
    (like an array). These values are considered owned by the [`Vec`](vec-struct/vec-struct.md).

It is sound to create a [`Vec`](vec-struct/vec-struct.md) from parts that satisfy these invariants.

Conversely, the memory backing `ptr` obtained from [`Vec::as_mut_ptr`](vec-struct/raw-parts/as-mut-ptr.md) or
[`Vec::into_raw_parts_with_allocator`](vec-struct/raw-parts/into-raw-parts-with-allocator-and-into-parts.md#into_raw_parts_with_allocator)-like methods may be deallocated
using the allocator, with layout [`Layout::array::<T>(cap)`](../../core/alloc/layout-struct/array-repeat-and-repeat-packed.md), provided
that [`size_of::<T>()`](../../core/mem/size-of-function.md) or `cap` is non-zero.
To automatically handle the case where the allocation is zero-sized,
it is recommended to use [`Vec::from_raw_parts_in`](vec-struct/raw-parts/from-raw-parts-in.md), instead of manually
deallocating.

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs).
