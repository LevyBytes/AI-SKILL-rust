# `NonNull`: `offset_from`

```rust
pub const unsafe fn offset_from(self, origin: NonNull<T>) -> isize
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.80.0; const since 1.80.0.

[Distance between two pointers in one allocation, in units of `T`](../../primitive-types/pointer-type/arithmetic/offset-from-on-const-pointers.md).

[The same as subtracting the addresses, with more undefined behavior](../../primitive-types/pointer-type/arithmetic/offset-from-on-const-pointers.md).

[Main use: the length of an array from its start and end pointers](../../primitive-types/pointer-type/arithmetic/offset-from-on-const-pointers.md).

All of the following safety requirements are trivially satisfied for this usecase.

## Safety

If any of the following conditions are violated, the result is Undefined Behavior:

* `self` and `origin` must either

  * [The same address, or both pointers from one allocation with the range in bounds](../../primitive-types/pointer-type/arithmetic/offset-from-on-const-pointers.md#safety).

* The distance between the pointers, in bytes, must be an exact multiple
  of the size of `T`.

[Why the distance cannot overflow an `isize`](../../primitive-types/pointer-type/arithmetic/offset-from-on-const-pointers.md#safety).

[Why both pointers must come from one allocation, and what to use otherwise](../../primitive-types/pointer-type/arithmetic/offset-from-on-const-pointers.md#safety).

## Panics

This function panics if `T` is a Zero-Sized Type ("ZST").

## Examples

Basic usage:

```rust
use std::ptr::NonNull;

let a = [0; 5];
let ptr1: NonNull<u32> = NonNull::from(&a[1]);
let ptr2: NonNull<u32> = NonNull::from(&a[3]);
unsafe {
    assert_eq!(ptr2.offset_from(ptr1), 2);
    assert_eq!(ptr1.offset_from(ptr2), -2);
    assert_eq!(ptr1.offset(2), ptr2);
    assert_eq!(ptr2.offset(-2), ptr1);
}
```

*Incorrect* usage:

```rust,no_run
use std::ptr::NonNull;

let ptr1 = NonNull::new(Box::into_raw(Box::new(0u8))).unwrap();
let ptr2 = NonNull::new(Box::into_raw(Box::new(1u8))).unwrap();
let diff = (ptr2.addr().get() as isize).wrapping_sub(ptr1.addr().get() as isize);
// Make ptr2_other an "alias" of ptr2.add(1), but derived from ptr1.
let diff_plus_1 = diff.wrapping_add(1);
let ptr2_other = NonNull::new(ptr1.as_ptr().wrapping_byte_offset(diff_plus_1)).unwrap();
assert_eq!(ptr2.addr(), ptr2_other.addr());
// Since ptr2_other and ptr2 are derived from pointers to different objects,
// computing their offset is undefined behavior, even though
// they point to addresses that are in-bounds of the same object!

let one = unsafe { ptr2_other.offset_from(ptr2) }; // Undefined Behavior! ⚠️
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L802).
