# `slice`: `last_chunk` and `last_chunk_mut`

## `last_chunk`

```rust
pub const fn last_chunk<const N: usize>(&self) -> Option<&[T; N]>
```

`impl<T> [T]`. Stable since 1.77.0; const since 1.80.0.

Returns an array reference to the last `N` items in the slice.

If the slice is not at least `N` in length, this will return `None`.

### Examples

```rust
let u = [10, 40, 30];
assert_eq!(Some(&[40, 30]), u.last_chunk::<2>());

let v: &[i32] = &[10];
assert_eq!(None, v.last_chunk::<2>());

let w: &[i32] = &[];
assert_eq!(Some(&[]), w.last_chunk::<0>());
```

## `last_chunk_mut`

```rust
pub const fn last_chunk_mut<const N: usize>(&mut self) -> Option<&mut [T; N]>
```

`impl<T> [T]`. Stable since 1.77.0; const since 1.83.0.

Returns a mutable array reference to the last `N` items in the slice.

If the slice is not at least `N` in length, this will return `None`.

### Examples

```rust
let x = &mut [0, 1, 2];

if let Some(last) = x.last_chunk_mut::<2>() {
    last[0] = 10;
    last[1] = 20;
}
assert_eq!(x, &[0, 10, 20]);

assert_eq!(None, x.last_chunk_mut::<4>());
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L511).
