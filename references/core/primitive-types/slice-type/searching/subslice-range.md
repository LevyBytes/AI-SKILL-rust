# `slice`: `subslice_range`

```rust
#[must_use]
pub fn subslice_range(&self, subslice: &[T]) -> Option<Range<usize>>
```

`impl<T> [T]`. Stable since 1.98.0.

Returns the range of indices that a subslice points to.

Returns `None` if `subslice` does not point within the slice or if it is not aligned with the
elements in the slice.

This method **does not compare elements**. Instead, this method finds the location in the slice that
`subslice` was obtained from. To find the index of a subslice via comparison, instead use
[`.windows()`](../chunks-and-windows/windows-and-array-windows.md#windows)[`.position()`](../../../iter/iterator-trait/searching/position.md).

This method is useful for extending slice iterators like [`slice::split`](../splitting/split-and-split-mut.md#split).

Note that this may return a false positive (either `Some(0..0)` or `Some(self.len()..self.len())`)
if `subslice` has a length of zero and points to the beginning or end of another, separate, slice.

## Panics

Panics if `T` is zero-sized.

## Examples

Basic usage:

```rust
use core::range::Range;

let nums = &[0, 5, 10, 0, 0, 5];

let mut iter = nums
    .split(|t| *t == 0)
    .map(|n| nums.subslice_range(n).unwrap());

assert_eq!(iter.next(), Some(Range { start: 0, end: 0 }));
assert_eq!(iter.next(), Some(Range { start: 1, end: 3 }));
assert_eq!(iter.next(), Some(Range { start: 4, end: 4 }));
assert_eq!(iter.next(), Some(Range { start: 5, end: 6 }));
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L5334).
