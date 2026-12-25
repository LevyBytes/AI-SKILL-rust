# `slice`: `windows` and `array_windows`

## `windows`

```rust
pub fn windows(&self, size: usize) -> Windows<'_, T>
```

`impl<T> [T]`. Stable since 1.0.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over all contiguous windows of length
`size`. The windows overlap. If the slice is shorter than
`size`, the iterator returns no values.

### Panics

Panics if `size` is zero.

### Examples

```rust
let slice = ['l', 'o', 'r', 'e', 'm'];
let mut iter = slice.windows(3);
assert_eq!(iter.next().unwrap(), &['l', 'o', 'r']);
assert_eq!(iter.next().unwrap(), &['o', 'r', 'e']);
assert_eq!(iter.next().unwrap(), &['r', 'e', 'm']);
assert!(iter.next().is_none());
```

If the slice is shorter than `size`:

```rust
let slice = ['f', 'o', 'o'];
let mut iter = slice.windows(4);
assert!(iter.next().is_none());
```

Because the [Iterator](../../../iter/iterator-trait/iterator-trait-and-item.md) trait cannot represent the required lifetimes,
there is no `windows_mut` analog to `windows`;
`[0,1,2].windows_mut(2).collect()` would violate [the rules of references](../../../../book/understanding-ownership/the-rules-of-references.md#the-rules-of-references)
(though a [LendingIterator](https://blog.rust-lang.org/2022/10/28/gats-stabilization.html) analog is possible). You can sometimes use
[`Cell::as_slice_of_cells`](../../../cell/cell-struct/as-slice-of-cells-and-as-array-of-cells.md#as_slice_of_cells) in
conjunction with `windows` instead:

```rust
use std::cell::Cell;

let mut array = ['R', 'u', 's', 't', ' ', '2', '0', '1', '5'];
let slice = &mut array[..];
let slice_of_cells: &[Cell<char>] = Cell::from_mut(slice).as_slice_of_cells();
for w in slice_of_cells.windows(3) {
    Cell::swap(&w[0], &w[2]);
}
assert_eq!(array, ['s', 't', ' ', '2', '0', '1', '5', 'u', 'R']);
```

## `array_windows`

```rust
pub fn array_windows<const N: usize>(&self) -> ArrayWindows<'_, T, N>
```

`impl<T> [T]`. Stable since 1.94.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over overlapping windows of `N` elements of a slice,
starting at the beginning of the slice.

This is the const generic equivalent of [`windows`](#windows).

If `N` is greater than the size of the slice, it will return no windows.

### Panics

Panics if `N` is zero.

Note that this check is against a const generic parameter, not a runtime
value, and thus a particular monomorphization will either always panic
or it will never panic.

### Examples

```rust
let slice = [0, 1, 2, 3];
let mut iter = slice.array_windows();
assert_eq!(iter.next().unwrap(), &[0, 1]);
assert_eq!(iter.next().unwrap(), &[1, 2]);
assert_eq!(iter.next().unwrap(), &[2, 3]);
assert!(iter.next().is_none());
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L1116).
