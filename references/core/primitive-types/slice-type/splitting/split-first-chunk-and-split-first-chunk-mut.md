# `slice`: `split_first_chunk` and `split_first_chunk_mut`

## `split_first_chunk`

```rust
pub const fn split_first_chunk<const N: usize>(&self) -> Option<(&[T; N], &[T])>
```

`impl<T> [T]`. Stable since 1.77.0; const since 1.77.0.

Returns an array reference to the first `N` items in the slice and the remaining slice.

If the slice is not at least `N` in length, this will return `None`.

### Examples

```rust
let x = &[0, 1, 2];

if let Some((first, elements)) = x.split_first_chunk::<2>() {
    assert_eq!(first, &[0, 1]);
    assert_eq!(elements, &[2]);
}

assert_eq!(None, x.split_first_chunk::<4>());
```

## `split_first_chunk_mut`

```rust
pub const fn split_first_chunk_mut<const N: usize>(
    &mut self,
) -> Option<(&mut [T; N], &mut [T])>
```

`impl<T> [T]`. Stable since 1.77.0; const since 1.83.0.

Returns a mutable array reference to the first `N` items in the slice and the remaining
slice.

If the slice is not at least `N` in length, this will return `None`.

### Examples

```rust
let x = &mut [0, 1, 2];

if let Some((first, elements)) = x.split_first_chunk_mut::<2>() {
    first[0] = 3;
    first[1] = 4;
    elements[0] = 5;
}
assert_eq!(x, &[3, 4, 5]);

assert_eq!(None, x.split_first_chunk_mut::<4>());
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L389).
