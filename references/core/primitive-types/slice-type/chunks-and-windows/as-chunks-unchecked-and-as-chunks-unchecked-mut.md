# `slice`: `as_chunks_unchecked` and `as_chunks_unchecked_mut`

## `as_chunks_unchecked`

```rust
#[must_use]
pub const unsafe fn as_chunks_unchecked<const N: usize>(&self) -> &[[T; N]]
```

`impl<T> [T]`. Stable since 1.88.0; const since 1.88.0.

Splits the slice into a slice of `N`-element arrays,
assuming that there's no remainder.

This is the inverse operation to [`as_flattened`](as-flattened-and-as-flattened-mut.md#as_flattened).

As this is `unsafe`, consider whether you could use [`as_chunks`](as-chunks-and-as-chunks-mut.md#as_chunks) or
[`as_rchunks`](as-rchunks-and-as-rchunks-mut.md#as_rchunks) instead, perhaps via something like
`if let (chunks, []) = slice.as_chunks()` or
`let (chunks, []) = slice.as_chunks() else { unreachable!() };`.

### Safety

This may only be called when

- The slice splits exactly into `N`-element chunks (aka `self.len() % N == 0`).
- `N != 0`.

### Examples

```rust
let slice: &[char] = &['l', 'o', 'r', 'e', 'm', '!'];
let chunks: &[[char; 1]] =
    // SAFETY: 1-element chunks never have remainder
    unsafe { slice.as_chunks_unchecked() };
assert_eq!(chunks, &[['l'], ['o'], ['r'], ['e'], ['m'], ['!']]);
let chunks: &[[char; 3]] =
    // SAFETY: The slice length (6) is a multiple of 3
    unsafe { slice.as_chunks_unchecked() };
assert_eq!(chunks, &[['l', 'o', 'r'], ['e', 'm', '!']]);

// These would be unsound:
// let chunks: &[[_; 5]] = slice.as_chunks_unchecked() // The slice length is not a multiple of 5
// let chunks: &[[_; 0]] = slice.as_chunks_unchecked() // Zero-length chunks are never allowed
```

## `as_chunks_unchecked_mut`

```rust
#[must_use]
pub const unsafe fn as_chunks_unchecked_mut<const N: usize>(&mut self) -> &mut [[T; N]]
```

`impl<T> [T]`. Stable since 1.88.0; const since 1.88.0.

Splits the slice into a slice of `N`-element arrays,
assuming that there's no remainder.

This is the inverse operation to [`as_flattened_mut`](as-flattened-and-as-flattened-mut.md#as_flattened_mut).

As this is `unsafe`, consider whether you could use [`as_chunks_mut`](as-chunks-and-as-chunks-mut.md#as_chunks_mut) or
[`as_rchunks_mut`](as-rchunks-and-as-rchunks-mut.md#as_rchunks_mut) instead, perhaps via something like
`if let (chunks, []) = slice.as_chunks_mut()` or
`let (chunks, []) = slice.as_chunks_mut() else { unreachable!() };`.

### Safety

This may only be called when

- The slice splits exactly into `N`-element chunks (aka `self.len() % N == 0`).
- `N != 0`.

### Examples

```rust
let slice: &mut [char] = &mut ['l', 'o', 'r', 'e', 'm', '!'];
let chunks: &mut [[char; 1]] =
    // SAFETY: 1-element chunks never have remainder
    unsafe { slice.as_chunks_unchecked_mut() };
chunks[0] = ['L'];
assert_eq!(chunks, &[['L'], ['o'], ['r'], ['e'], ['m'], ['!']]);
let chunks: &mut [[char; 3]] =
    // SAFETY: The slice length (6) is a multiple of 3
    unsafe { slice.as_chunks_unchecked_mut() };
chunks[1] = ['a', 'x', '?'];
assert_eq!(slice, &['L', 'o', 'r', 'a', 'x', '?']);

// These would be unsound:
// let chunks: &[[_; 5]] = slice.as_chunks_unchecked_mut() // The slice length is not a multiple of 5
// let chunks: &[[_; 0]] = slice.as_chunks_unchecked_mut() // Zero-length chunks are never allowed
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L1339).
