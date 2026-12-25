# `slice`: `split_last_chunk` and `split_last_chunk_mut`

## `split_last_chunk`

```rust
pub const fn split_last_chunk<const N: usize>(&self) -> Option<(&[T], &[T; N])>
```

`impl<T> [T]`. Stable since 1.77.0; const since 1.77.0.

Returns an array reference to the last `N` items in the slice and the remaining slice.

If the slice is not at least `N` in length, this will return `None`.

### Examples

```rust
let x = &[0, 1, 2];

if let Some((elements, last)) = x.split_last_chunk::<2>() {
    assert_eq!(elements, &[0]);
    assert_eq!(last, &[1, 2]);
}

assert_eq!(None, x.split_last_chunk::<4>());
```

## `split_last_chunk_mut`

```rust
pub const fn split_last_chunk_mut<const N: usize>(
    &mut self,
) -> Option<(&mut [T], &mut [T; N])>
```

`impl<T> [T]`. Stable since 1.77.0; const since 1.83.0.

Returns a mutable array reference to the last `N` items in the slice and the remaining
slice.

If the slice is not at least `N` in length, this will return `None`.

### Examples

```rust
let x = &mut [0, 1, 2];

if let Some((elements, last)) = x.split_last_chunk_mut::<2>() {
    last[0] = 3;
    last[1] = 4;
    elements[0] = 5;
}
assert_eq!(x, &[5, 3, 4]);

assert_eq!(None, x.split_last_chunk_mut::<4>());
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L449).
