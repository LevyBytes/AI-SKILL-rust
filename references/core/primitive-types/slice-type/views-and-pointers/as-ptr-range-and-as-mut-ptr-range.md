# `slice`: `as_ptr_range` and `as_mut_ptr_range`

## `as_ptr_range`

```rust
#[must_use]
pub const fn as_ptr_range(&self) -> Range<*const T>
```

`impl<T> [T]`. Stable since 1.48.0; const since 1.61.0.

Returns the two raw pointers spanning the slice.

The returned range is half-open, which means that the end pointer
points *one past* the last element of the slice. This way, an empty
slice is represented by two equal pointers, and the difference between
the two pointers represents the size of the slice.

See [`as_ptr`](as-ptr-and-as-mut-ptr.md#as_ptr) for warnings on using these pointers. The end pointer
requires extra caution, as it does not point to a valid element in the
slice.

[Ranges given by two pointers, as in C++](../../../slice/from-ptr-range-function.md).

It can also be useful to check if a pointer to an element refers to an
element of this slice:

```rust
let a = [1, 2, 3];
let x = &a[1] as *const _;
let y = &5 as *const _;

assert!(a.as_ptr_range().contains(&x));
assert!(!a.as_ptr_range().contains(&y));
```

## `as_mut_ptr_range`

```rust
#[must_use]
pub const fn as_mut_ptr_range(&mut self) -> Range<*mut T>
```

`impl<T> [T]`. Stable since 1.48.0; const since 1.61.0.

Returns the two unsafe mutable pointers spanning the slice.

The returned range is half-open, which means that the end pointer
points *one past* the last element of the slice. This way, an empty
slice is represented by two equal pointers, and the difference between
the two pointers represents the size of the slice.

See [`as_mut_ptr`](as-ptr-and-as-mut-ptr.md#as_mut_ptr) for warnings on using these pointers. The end
pointer requires extra caution, as it does not point to a valid element
in the slice.

[Ranges given by two pointers, as in C++](../../../slice/from-ptr-range-function.md).

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L798).
