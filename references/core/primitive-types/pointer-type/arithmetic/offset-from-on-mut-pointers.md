# `*mut T`: `offset_from`

```rust
pub const unsafe fn offset_from(self, origin: *const T) -> isize
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.47.0; const since 1.65.0.

[Distance between two pointers in one allocation, in units of `T`](offset-from-on-const-pointers.md).

[The same as subtracting the addresses, with more undefined behavior](offset-from-on-const-pointers.md).

[Main use: the length of an array from its start and end pointers](offset-from-on-const-pointers.md).

All of the following safety requirements are trivially satisfied for this usecase.

## Safety

If any of the following conditions are violated, the result is Undefined Behavior:

* `self` and `origin` must either

  * [The same address, or both pointers from one allocation with the range in bounds](offset-from-on-const-pointers.md#safety).

* The distance between the pointers, in bytes, must be an exact multiple
  of the size of `T`.

[Why the distance cannot overflow an `isize`](offset-from-on-const-pointers.md#safety).

[Why both pointers must come from one allocation, and what to use otherwise](offset-from-on-const-pointers.md#safety).

## Panics

This function panics if `T` is a Zero-Sized Type ("ZST").

## Examples

Basic usage:

```rust
let mut a = [0; 5];
let ptr1: *mut i32 = &mut a[1];
let ptr2: *mut i32 = &mut a[3];
unsafe {
    assert_eq!(ptr2.offset_from(ptr1), 2);
    assert_eq!(ptr1.offset_from(ptr2), -2);
    assert_eq!(ptr1.offset(2), ptr2);
    assert_eq!(ptr2.offset(-2), ptr1);
}
```

*Incorrect* usage:

```rust,no_run
let ptr1 = Box::into_raw(Box::new(0u8));
let ptr2 = Box::into_raw(Box::new(1u8));
let diff = (ptr2 as isize).wrapping_sub(ptr1 as isize);
// Make ptr2_other an "alias" of ptr2.add(1), but derived from ptr1.
let ptr2_other = (ptr1 as *mut u8).wrapping_offset(diff).wrapping_offset(1);
assert_eq!(ptr2 as usize, ptr2_other as usize);
// Since ptr2_other and ptr2 are derived from pointers to different objects,
// computing their offset is undefined behavior, even though
// they point to addresses that are in-bounds of the same object!
unsafe {
    let one = ptr2_other.offset_from(ptr2); // Undefined Behavior! ⚠️
}
```

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L799).
