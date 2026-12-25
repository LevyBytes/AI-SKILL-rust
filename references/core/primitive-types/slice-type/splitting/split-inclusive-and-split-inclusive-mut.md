# `slice`: `split_inclusive` and `split_inclusive_mut`

## `split_inclusive`

```rust
pub fn split_inclusive<F>(&self, pred: F) -> SplitInclusive<'_, T, F>
where
    F: FnMut(&T) -> bool,
```

`impl<T> [T]`. Stable since 1.51.0.

Returns an iterator over subslices separated by elements that match
`pred`. The matched element is contained in the end of the previous
subslice as a terminator.

### Examples

```rust
let slice = [10, 40, 33, 20];
let mut iter = slice.split_inclusive(|num| num % 3 == 0);

assert_eq!(iter.next().unwrap(), &[10, 40, 33]);
assert_eq!(iter.next().unwrap(), &[20]);
assert!(iter.next().is_none());
```

If the last element of the slice is matched,
that element will be considered the terminator of the preceding slice.
That slice will be the last item returned by the iterator.

```rust
let slice = [3, 10, 40, 33];
let mut iter = slice.split_inclusive(|num| num % 3 == 0);

assert_eq!(iter.next().unwrap(), &[3]);
assert_eq!(iter.next().unwrap(), &[10, 40, 33]);
assert!(iter.next().is_none());
```

## `split_inclusive_mut`

```rust
pub fn split_inclusive_mut<F>(&mut self, pred: F) -> SplitInclusiveMut<'_, T, F>
where
    F: FnMut(&T) -> bool,
```

`impl<T> [T]`. Stable since 1.51.0.

Returns an iterator over mutable subslices separated by elements that
match `pred`. The matched element is contained in the previous
subslice as a terminator.

### Examples

```rust
let mut v = [10, 40, 30, 20, 60, 50];

for group in v.split_inclusive_mut(|num| *num % 3 == 0) {
    let terminator_idx = group.len()-1;
    group[terminator_idx] = 1;
}
assert_eq!(v, [10, 40, 1, 20, 1, 1]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L2313).
