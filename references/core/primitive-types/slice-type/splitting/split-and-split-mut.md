# `slice`: `split` and `split_mut`

## `split`

```rust
pub fn split<F>(&self, pred: F) -> Split<'_, T, F>
where
    F: FnMut(&T) -> bool,
```

`impl<T> [T]`. Stable since 1.0.0.

Returns an iterator over subslices separated by elements that match
`pred`. The matched element is not contained in the subslices.

### Examples

```rust
let slice = [10, 40, 33, 20];
let mut iter = slice.split(|num| num % 3 == 0);

assert_eq!(iter.next().unwrap(), &[10, 40]);
assert_eq!(iter.next().unwrap(), &[20]);
assert!(iter.next().is_none());
```

If the first element is matched, an empty slice will be the first item
returned by the iterator. Similarly, if the last element in the slice
is matched, an empty slice will be the last item returned by the
iterator:

```rust
let slice = [10, 40, 33];
let mut iter = slice.split(|num| num % 3 == 0);

assert_eq!(iter.next().unwrap(), &[10, 40]);
assert_eq!(iter.next().unwrap(), &[]);
assert!(iter.next().is_none());
```

If two matched elements are directly adjacent, an empty slice will be
present between them:

```rust
let slice = [10, 6, 33, 20];
let mut iter = slice.split(|num| num % 3 == 0);

assert_eq!(iter.next().unwrap(), &[10]);
assert_eq!(iter.next().unwrap(), &[]);
assert_eq!(iter.next().unwrap(), &[20]);
assert!(iter.next().is_none());
```

## `split_mut`

```rust
pub fn split_mut<F>(&mut self, pred: F) -> SplitMut<'_, T, F>
where
    F: FnMut(&T) -> bool,
```

`impl<T> [T]`. Stable since 1.0.0.

Returns an iterator over mutable subslices separated by elements that
match `pred`. The matched element is not contained in the subslices.

### Examples

```rust
let mut v = [10, 40, 30, 20, 60, 50];

for group in v.split_mut(|num| *num % 3 == 0) {
    group[0] = 1;
}
assert_eq!(v, [1, 40, 30, 1, 60, 1]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L2255).
