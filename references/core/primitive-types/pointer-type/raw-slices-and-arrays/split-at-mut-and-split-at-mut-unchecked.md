# `*mut [T]`: `split_at_mut` and `split_at_mut_unchecked`

## `split_at_mut`

```rust
pub unsafe fn split_at_mut(self, mid: usize) -> (*mut [T], *mut [T])
```

`impl<T> *mut [T]`. Nightly-only: `raw_slice_split`.

Divides one mutable raw slice into two at an index.

[Which indices each of the two parts holds](../../slice-type/splitting/split-at-and-split-at-mut.md#split_at).

### Panics

Panics if `mid > len`.

### Safety

`mid` must be [in-bounds](../arithmetic/add-and-byte-add-on-const-pointers.md#add) of the underlying [allocation](../../../ptr/allocation.md#allocation).
Which means `self` must be dereferenceable and span a single allocation
that is at least `mid * size_of::<T>()` bytes long. Not upholding these
requirements is *[undefined behavior](../../../../language/unsafety/behavior-considered-undefined.md)* even if the resulting pointers are not used.

Since `len` being in-bounds is not a safety invariant of `*mut [T]` the
safety requirements of this method are the same as for [`split_at_mut_unchecked`](#split_at_mut_unchecked).
The explicit bounds check is only as useful as `len` is correct.

### Examples

```rust
#![feature(raw_slice_split)]

let mut v = [1, 0, 3, 0, 5, 6];
let ptr = &mut v as *mut [_];
unsafe {
    let (left, right) = ptr.split_at_mut(2);
    assert_eq!(&*left, [1, 0]);
    assert_eq!(&*right, [3, 0, 5, 6]);
}
```

## `split_at_mut_unchecked`

```rust
pub unsafe fn split_at_mut_unchecked(self, mid: usize) -> (*mut [T], *mut [T])
```

`impl<T> *mut [T]`. Nightly-only: `raw_slice_split`.

Divides one mutable raw slice into two at an index, without doing bounds checking.

[Which indices each of the two parts holds](../../slice-type/splitting/split-at-and-split-at-mut.md#split_at).

### Safety

`mid` must be [in-bounds](../arithmetic/add-and-byte-add-on-const-pointers.md#add) of the underlying [allocation](../../../ptr/allocation.md#allocation).
Which means `self` must be dereferenceable and span a single allocation
that is at least `mid * size_of::<T>()` bytes long. Not upholding these
requirements is *[undefined behavior](../../../../language/unsafety/behavior-considered-undefined.md)* even if the resulting pointers are not used.

### Examples

```rust
#![feature(raw_slice_split)]

let mut v = [1, 0, 3, 0, 5, 6];
// scoped to restrict the lifetime of the borrows
unsafe {
    let ptr = &mut v as *mut [_];
    let (left, right) = ptr.split_at_mut_unchecked(2);
    assert_eq!(&*left, [1, 0]);
    assert_eq!(&*right, [3, 0, 5, 6]);
    (&mut *left)[1] = 2;
    (&mut *right)[1] = 4;
}
assert_eq!(v, [1, 2, 3, 4, 5, 6]);
```

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L1803).
