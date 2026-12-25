# `*const T`: `offset_from_unsigned` and `byte_offset_from_unsigned`

## `offset_from_unsigned`

```rust
pub const unsafe fn offset_from_unsigned(self, origin: *const T) -> usize
where
    T: Sized,
```

`impl<T: PointeeSized> *const T`. Stable since 1.87.0; const since 1.87.0.

Calculates the distance between two pointers within the same allocation, *where it's known that
`self` is equal to or greater than `origin`*. The returned value is in
units of T: the distance in bytes is divided by `size_of::<T>()`.

This computes the same value that [`offset_from`](offset-from-on-const-pointers.md)
would compute, but with the added precondition that the offset is
guaranteed to be non-negative.  This method is equivalent to
`usize::try_from(self.offset_from(origin)).unwrap_unchecked()`,
but it provides slightly more information to the optimizer, which can
sometimes allow it to optimize slightly better with some backends.

This method can be thought of as recovering the `count` that was passed
to [`add`](add-and-byte-add-on-const-pointers.md#add) (or, with the parameters in the other order,
to [`sub`](sub-and-byte-sub-on-const-pointers.md#sub)).  The following are all equivalent, assuming
that their safety preconditions are met:

```rust
# unsafe fn blah(ptr: *const i32, origin: *const i32, count: usize) -> bool { unsafe {
ptr.offset_from_unsigned(origin) == count
# &&
origin.add(count) == ptr
# &&
ptr.sub(count) == origin
# } }
```

### Safety

- The distance between the pointers must be non-negative (`self >= origin`)

- *All* the safety conditions of [`offset_from`](offset-from-on-const-pointers.md)
  apply to this method as well; see it for the full details.

Importantly, despite the return type of this method being able to represent
a larger offset, it's still *not permitted* to pass pointers which differ
by more than `isize::MAX` *bytes*.  As such, the result of this method will
always be less than or equal to `isize::MAX as usize`.

### Panics

This function panics if `T` is a Zero-Sized Type ("ZST").

### Examples

```rust
let a = [0; 5];
let ptr1: *const i32 = &a[1];
let ptr2: *const i32 = &a[3];
unsafe {
    assert_eq!(ptr2.offset_from_unsigned(ptr1), 2);
    assert_eq!(ptr1.add(2), ptr2);
    assert_eq!(ptr2.sub(2), ptr1);
    assert_eq!(ptr2.offset_from_unsigned(ptr2), 0);
}

// This would be incorrect, as the pointers are not correctly ordered:
// ptr1.offset_from_unsigned(ptr2)
```

## `byte_offset_from_unsigned`

```rust
pub const unsafe fn byte_offset_from_unsigned<U: ?Sized>(self, origin: *const U) -> usize
```

`impl<T: PointeeSized> *const T`. Stable since 1.87.0; const since 1.87.0.

Calculates the distance between two pointers within the same allocation, *where it's known that
`self` is equal to or greater than `origin`*. The returned value is in
units of **bytes**.

This is purely a convenience for casting to a `u8` pointer and
using [`offset_from_unsigned`](#offset_from_unsigned) on it.
See that method for documentation and safety requirements.

For non-`Sized` pointees this operation considers only the data pointers,
ignoring the metadata.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L706).
