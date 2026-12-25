# `slice`: `as_rchunks` and `as_rchunks_mut`

## `as_rchunks`

```rust
#[must_use]
pub const fn as_rchunks<const N: usize>(&self) -> (&[T], &[[T; N]])
```

`impl<T> [T]`. Stable since 1.88.0; const since 1.88.0.

Splits the slice into a slice of `N`-element arrays,
starting at the end of the slice,
and a remainder slice with length strictly less than `N`.

The remainder is meaningful in the division sense.  Given
`let (remainder, chunks) = slice.as_rchunks()`, then:

- `remainder.len()` equals `slice.len() % N`,
- `chunks.len()` equals `slice.len() / N`, and
- `slice.len()` equals `chunks.len() * N + remainder.len()`.

You can flatten the chunks back into a slice-of-`T` with [`as_flattened`](as-flattened-and-as-flattened-mut.md#as_flattened).

### Panics

Panics if `N` is zero.

[The check runs on a const generic parameter, not at run time](windows-and-array-windows.md#panics-1).

### Examples

```rust
let slice = ['l', 'o', 'r', 'e', 'm'];
let (remainder, chunks) = slice.as_rchunks();
assert_eq!(remainder, &['l']);
assert_eq!(chunks, &[['o', 'r'], ['e', 'm']]);
```

## `as_rchunks_mut`

```rust
#[must_use]
pub const fn as_rchunks_mut<const N: usize>(&mut self) -> (&mut [T], &mut [[T; N]])
```

`impl<T> [T]`. Stable since 1.88.0; const since 1.88.0.

Splits the slice into a slice of `N`-element arrays,
starting at the end of the slice,
and a remainder slice with length strictly less than `N`.

The remainder is meaningful in the division sense.  Given
`let (remainder, chunks) = slice.as_rchunks_mut()`, then:

- `remainder.len()` equals `slice.len() % N`,
- `chunks.len()` equals `slice.len() / N`, and
- `slice.len()` equals `chunks.len() * N + remainder.len()`.

You can flatten the chunks back into a slice-of-`T` with [`as_flattened_mut`](as-flattened-and-as-flattened-mut.md#as_flattened_mut).

### Panics

Panics if `N` is zero.

[The check runs on a const generic parameter, not at run time](windows-and-array-windows.md#panics-1).

### Examples

```rust
let v = &mut [0, 0, 0, 0, 0];
let mut count = 1;

let (remainder, chunks) = v.as_rchunks_mut();
remainder[0] = 9;
for chunk in chunks {
    *chunk = [count; 2];
    count += 1;
}
assert_eq!(v, &[9, 1, 1, 2, 2]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L1446).
