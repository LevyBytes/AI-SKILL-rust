# `slice`: `first_chunk` and `first_chunk_mut`

## `first_chunk`

```rust
pub const fn first_chunk<const N: usize>(&self) -> Option<&[T; N]>
```

`impl<T> [T]`. Stable since 1.77.0; const since 1.77.0.

Returns an array reference to the first `N` items in the slice.

If the slice is not at least `N` in length, this will return `None`.

### Examples

```rust
let u = [10, 40, 30];
assert_eq!(Some(&[10, 40]), u.first_chunk::<2>());

let v: &[i32] = &[10];
assert_eq!(None, v.first_chunk::<2>());

let w: &[i32] = &[];
assert_eq!(Some(&[]), w.first_chunk::<0>());
```

## `first_chunk_mut`

```rust
pub const fn first_chunk_mut<const N: usize>(&mut self) -> Option<&mut [T; N]>
```

`impl<T> [T]`. Stable since 1.77.0; const since 1.83.0.

Returns a mutable array reference to the first `N` items in the slice.

If the slice is not at least `N` in length, this will return `None`.

### Examples

```rust
let x = &mut [0, 1, 2];

if let Some(first) = x.first_chunk_mut::<2>() {
    first[0] = 5;
    first[1] = 4;
}
assert_eq!(x, &[5, 4, 2]);

assert_eq!(None, x.first_chunk_mut::<4>());
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L329).
