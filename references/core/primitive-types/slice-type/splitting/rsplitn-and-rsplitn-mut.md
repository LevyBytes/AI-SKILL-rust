# `slice`: `rsplitn` and `rsplitn_mut`

## `rsplitn`

```rust
pub fn rsplitn<F>(&self, n: usize, pred: F) -> RSplitN<'_, T, F>
where
    F: FnMut(&T) -> bool,
```

`impl<T> [T]`. Stable since 1.0.0.

Returns an iterator over subslices separated by elements that match
`pred` limited to returning at most `n` items. This starts at the end of
the slice and works backwards. The matched element is not contained in
the subslices.

The last element returned, if any, will contain the remainder of the
slice.

### Examples

Print the slice split once, starting from the end, by numbers divisible
by 3 (i.e., `[50]`, `[10, 40, 30, 20]`):

```rust
let v = [10, 40, 30, 20, 60, 50];

for group in v.rsplitn(2, |num| *num % 3 == 0) {
    println!("{group:?}");
}
```

## `rsplitn_mut`

```rust
pub fn rsplitn_mut<F>(&mut self, n: usize, pred: F) -> RSplitNMut<'_, T, F>
where
    F: FnMut(&T) -> bool,
```

`impl<T> [T]`. Stable since 1.0.0.

Returns an iterator over subslices separated by elements that match
`pred` limited to returning at most `n` items. This starts at the end of
the slice and works backwards. The matched element is not contained in
the subslices.

The last element returned, if any, will contain the remainder of the
slice.

### Examples

```rust
let mut s = [10, 40, 30, 20, 60, 50];

for group in s.rsplitn_mut(2, |num| *num % 3 == 0) {
    group[0] = 1;
}
assert_eq!(s, [1, 40, 30, 20, 60, 1]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L2482).
