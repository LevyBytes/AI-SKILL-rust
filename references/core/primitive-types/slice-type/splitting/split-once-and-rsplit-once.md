# `slice`: `split_once` and `rsplit_once`

## `split_once`

```rust
pub fn split_once<F>(&self, pred: F) -> Option<(&[T], &[T])>
where
    F: FnMut(&T) -> bool,
```

`impl<T> [T]`. Nightly-only: `slice_split_once`.

Splits the slice on the first element that matches the specified
predicate.

If any matching elements are present in the slice, returns the prefix
before the match and suffix after. The matching element itself is not
included. If no elements match, returns `None`.

### Examples

```rust
#![feature(slice_split_once)]
let s = [1, 2, 3, 2, 4];
assert_eq!(s.split_once(|&x| x == 2), Some((
    &[1][..],
    &[3, 2, 4][..]
)));
assert_eq!(s.split_once(|&x| x == 0), None);
```

## `rsplit_once`

```rust
pub fn rsplit_once<F>(&self, pred: F) -> Option<(&[T], &[T])>
where
    F: FnMut(&T) -> bool,
```

`impl<T> [T]`. Nightly-only: `slice_split_once`.

Splits the slice on the last element that matches the specified
predicate.

If any matching elements are present in the slice, returns the prefix
before the match and suffix after. The matching element itself is not
included. If no elements match, returns `None`.

### Examples

```rust
#![feature(slice_split_once)]
let s = [1, 2, 3, 2, 4];
assert_eq!(s.rsplit_once(|&x| x == 2), Some((
    &[1, 2, 3][..],
    &[4][..]
)));
assert_eq!(s.rsplit_once(|&x| x == 0), None);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L2536).
