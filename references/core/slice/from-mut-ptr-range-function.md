# `std::slice::from_mut_ptr_range` function

```rust
pub const unsafe fn from_mut_ptr_range<'a, T>(range: Range<*mut T>) -> &'a mut [T]
```

`std::slice::from_mut_ptr_range`, also `core::slice::from_mut_ptr_range`. Nightly-only: `slice_from_ptr_range`; const is nightly-only: `const_slice_from_mut_ptr_range`.

Forms a mutable slice from a pointer range.

This is the same functionality as [`from_ptr_range`](from-ptr-range-function.md), except that a
mutable slice is returned.

[Ranges given by two pointers, as in C++](from-ptr-range-function.md).

## Safety

Behavior is undefined if any of the following conditions are violated:

* The `start` pointer of the range must be a non-null, [valid](../ptr/ptr-module-validity-and-alignment.md#safety) and properly aligned pointer
  to the first element of a slice.

* The `end` pointer must be a [valid](../ptr/ptr-module-validity-and-alignment.md#safety) and properly aligned pointer to *one past*
  the last element, such that the offset from the end to the start pointer is
  the length of the slice.

* The entire memory range of this slice must be contained within a single allocation!
  Slices can never span across multiple allocations.

* The range must contain `N` consecutive properly initialized values of type `T`.

* The memory referenced by the returned slice must not be accessed through any other pointer
  (not derived from the return value) for the duration of lifetime `'a`.
  Both read and write accesses are forbidden.

* The total length of the range must be no larger than `isize::MAX`,
  and adding that size to `start` must not "wrap around" the address space.
  See the safety documentation of [`pointer::offset`](../primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset).

Note that a range created from [`slice::as_mut_ptr_range`](../primitive-types/slice-type/views-and-pointers/as-ptr-range-and-as-mut-ptr-range.md#as_mut_ptr_range) fulfills these requirements.

## Panics

This function panics if `T` is a Zero-Sized Type (“ZST”).

## Caveat

[Choosing the lifetime of the returned slice](from-ptr-range-function.md#caveat).

## Examples

```rust
#![feature(slice_from_ptr_range)]

use core::slice;

let mut x = [1, 2, 3];
let range = x.as_mut_ptr_range();

unsafe {
    assert_eq!(slice::from_mut_ptr_range(range), &mut [1, 2, 3]);
}
```

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/raw.rs#L347).
