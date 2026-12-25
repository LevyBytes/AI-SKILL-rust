# `*mut T`: `offset_from_unsigned` and `byte_offset_from_unsigned`

## `offset_from_unsigned` for `*mut T`

```rust
pub const unsafe fn offset_from_unsigned(self, origin: *const T) -> usize
where
    T: Sized,
```

`impl<T: PointeeSized> *mut T`. Stable since 1.87.0; const since 1.87.0.

[Distance in units of `T`, when `self` is not below `origin`](offset-from-unsigned-on-const-pointers.md#offset_from_unsigned).

[Compared with `offset_from`: the offset is never negative](offset-from-unsigned-on-const-pointers.md#offset_from_unsigned).

This method can be thought of as recovering the `count` that was passed
to [`add`](add-and-byte-add-on-const-pointers.md#add) (or, with the parameters in the other order,
to [`sub`](sub-and-byte-sub-on-const-pointers.md#sub)).  The following are all equivalent, assuming
that their safety preconditions are met:

```rust
# unsafe fn blah(ptr: *mut i32, origin: *mut i32, count: usize) -> bool { unsafe {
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

[Pointers may differ by at most `isize::MAX` bytes](offset-from-unsigned-on-const-pointers.md#safety).

### Panics

This function panics if `T` is a Zero-Sized Type ("ZST").

### Examples

```rust
let mut a = [0; 5];
let p: *mut i32 = a.as_mut_ptr();
unsafe {
    let ptr1: *mut i32 = p.add(1);
    let ptr2: *mut i32 = p.add(3);

    assert_eq!(ptr2.offset_from_unsigned(ptr1), 2);
    assert_eq!(ptr1.add(2), ptr2);
    assert_eq!(ptr2.sub(2), ptr1);
    assert_eq!(ptr2.offset_from_unsigned(ptr2), 0);
}

// This would be incorrect, as the pointers are not correctly ordered:
// ptr1.offset_from(ptr2)
```

## `byte_offset_from_unsigned` for `*mut T`

```rust
pub const unsafe fn byte_offset_from_unsigned<U: ?Sized>(self, origin: *mut U) -> usize
```

`impl<T: PointeeSized> *mut T`. Stable since 1.87.0; const since 1.87.0.

[Distance in bytes, when `self` is not below `origin`](offset-from-unsigned-on-const-pointers.md#byte_offset_from_unsigned).

This is purely a convenience for casting to a `u8` pointer and
using [`offset_from_unsigned`](offset-from-unsigned-on-const-pointers.md#offset_from_unsigned) on it.
See that method for documentation and safety requirements.

For non-`Sized` pointees this operation considers only the data pointers,
ignoring the metadata.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L888).
