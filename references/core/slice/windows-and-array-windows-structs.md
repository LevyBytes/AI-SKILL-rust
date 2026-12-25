# `std::slice::Windows` and `ArrayWindows` structs

## `ArrayWindows` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct ArrayWindows<'a, T: 'a, const N: usize> { /* private fields */ }
```

`std::slice::ArrayWindows`, also `core::slice::ArrayWindows`. Stable since 1.94.0.

A windowed iterator over a slice in overlapping chunks (`N` elements at a
time), starting at the beginning of the slice

This struct is created by the [`array_windows`](../primitive-types/slice-type/chunks-and-windows/windows-and-array-windows.md#array_windows) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let slice = [0, 1, 2, 3];
let mut iter = slice.array_windows::<2>();
assert_eq!(iter.next(), Some(&[0, 1]));
assert_eq!(iter.next(), Some(&[1, 2]));
assert_eq!(iter.next(), Some(&[2, 3]));
assert_eq!(iter.next(), None);
```

### Trait implementations

```rust
impl<'a, T: Debug + 'a, const N: usize> Debug for ArrayWindows<'a, T, N>
impl<T, const N: usize> Clone for ArrayWindows<'_, T, N>
impl<'a, T, const N: usize> Iterator for ArrayWindows<'a, T, N>
impl<'a, T, const N: usize> DoubleEndedIterator for ArrayWindows<'a, T, N>
impl<T, const N: usize> ExactSizeIterator for ArrayWindows<'_, T, N>
impl<T, const N: usize> TrustedLen for ArrayWindows<'_, T, N>
impl<T, const N: usize> FusedIterator for ArrayWindows<'_, T, N>
```

## `Windows` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Windows<'a, T: 'a> { /* private fields */ }
```

`std::slice::Windows`, also `core::slice::Windows`. Stable since 1.0.0.

An iterator over overlapping subslices of length `size`.

This struct is created by the [`windows`](../primitive-types/slice-type/chunks-and-windows/windows-and-array-windows.md#windows) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let slice = ['r', 'u', 's', 't'];
let mut iter = slice.windows(2);
assert_eq!(iter.next(), Some(&['r', 'u'][..]));
assert_eq!(iter.next(), Some(&['u', 's'][..]));
assert_eq!(iter.next(), Some(&['s', 't'][..]));
assert_eq!(iter.next(), None);
```

### Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for Windows<'a, T>
impl<T> Clone for Windows<'_, T>
impl<'a, T> Iterator for Windows<'a, T>
impl<'a, T> DoubleEndedIterator for Windows<'a, T>
impl<T> ExactSizeIterator for Windows<'_, T>
impl<T> TrustedLen for Windows<'_, T>
impl<T> FusedIterator for Windows<'_, T>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L2179).
