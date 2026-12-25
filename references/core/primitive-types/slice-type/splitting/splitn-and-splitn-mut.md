# `slice`: `splitn` and `splitn_mut`

## `splitn`

```rust
pub fn splitn<F>(&self, n: usize, pred: F) -> SplitN<'_, T, F>
where
    F: FnMut(&T) -> bool,
```

`impl<T> [T]`. Stable since 1.0.0.

Returns an iterator over subslices separated by elements that match
`pred`, limited to returning at most `n` items. The matched element is
not contained in the subslices.

The last element returned, if any, will contain the remainder of the
slice.

### Examples

Print the slice split once by numbers divisible by 3 (i.e., `[10, 40]`,
`[20, 60, 50]`):

```rust
let v = [10, 40, 30, 20, 60, 50];

for group in v.splitn(2, |num| *num % 3 == 0) {
    println!("{group:?}");
}
```

## `splitn_mut`

```rust
pub fn splitn_mut<F>(&mut self, n: usize, pred: F) -> SplitNMut<'_, T, F>
where
    F: FnMut(&T) -> bool,
```

`impl<T> [T]`. Stable since 1.0.0.

Returns an iterator over mutable subslices separated by elements that match
`pred`, limited to returning at most `n` items. The matched element is
not contained in the subslices.

The last element returned, if any, will contain the remainder of the
slice.

### Examples

```rust
let mut v = [10, 40, 30, 20, 60, 50];

for group in v.splitn_mut(2, |num| *num % 3 == 0) {
    group[0] = 1;
}
assert_eq!(v, [1, 40, 30, 1, 60, 50]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L2427).
