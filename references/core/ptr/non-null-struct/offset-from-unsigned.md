# `NonNull`: `offset_from_unsigned`

```rust
pub const unsafe fn offset_from_unsigned(self, subtracted: NonNull<T>) -> usize
where
    T: Sized,
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.87.0; const since 1.87.0.

[Distance in units of `T`, when `self` is not below `origin`](../../primitive-types/pointer-type/arithmetic/offset-from-unsigned-on-const-pointers.md#offset_from_unsigned).

[Compared with `offset_from`: the offset is never negative](../../primitive-types/pointer-type/arithmetic/offset-from-unsigned-on-const-pointers.md#offset_from_unsigned); [`offset_from`](offset-from.md).

This method can be though of as recovering the `count` that was passed
to [`add`](add-and-byte-add.md#add) (or, with the parameters in the other order,
to [`sub`](sub-and-byte-sub.md#sub)).  The following are all equivalent, assuming
that their safety preconditions are met:

```rust
# unsafe fn blah(ptr: std::ptr::NonNull<u32>, origin: std::ptr::NonNull<u32>, count: usize) -> bool { unsafe {
ptr.offset_from_unsigned(origin) == count
# &&
origin.add(count) == ptr
# &&
ptr.sub(count) == origin
# } }
```

## Safety

- The distance between the pointers must be non-negative (`self >= origin`)

- *All* the safety conditions of [`offset_from`](offset-from.md)
  apply to this method as well; see it for the full details.

[Pointers may differ by at most `isize::MAX` bytes](../../primitive-types/pointer-type/arithmetic/offset-from-unsigned-on-const-pointers.md#safety).

## Panics

This function panics if `T` is a Zero-Sized Type ("ZST").

## Examples

```rust
use std::ptr::NonNull;

let a = [0; 5];
let ptr1: NonNull<u32> = NonNull::from(&a[1]);
let ptr2: NonNull<u32> = NonNull::from(&a[3]);
unsafe {
    assert_eq!(ptr2.offset_from_unsigned(ptr1), 2);
    assert_eq!(ptr1.add(2), ptr2);
    assert_eq!(ptr2.sub(2), ptr1);
    assert_eq!(ptr2.offset_from_unsigned(ptr2), 0);
}

// This would be incorrect, as the pointers are not correctly ordered:
// ptr1.offset_from_unsigned(ptr2)
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L893).
