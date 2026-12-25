# `Mask`: converting with `from_simd`, `from_simd_unchecked` and `to_simd`

## `from_simd`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
pub fn from_simd(value: Simd<T, N>) -> Self
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Converts a vector of integers to a mask, where 0 represents `false` and -1
represents `true`.

### Panics

Panics if any element is not 0 or -1.

## `from_simd_unchecked`

```rust
#[must_use = "method returns a new mask and does not mutate the original value"]
pub unsafe fn from_simd_unchecked(value: Simd<T, N>) -> Self
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Converts a vector of integers to a mask, where 0 represents `false` and -1
represents `true`.

### Safety

All elements must be either 0 or -1.

## `to_simd`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
pub fn to_simd(self) -> Simd<T, N>
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Converts the mask to a vector of integers, where 0 represents `false` and -1
represents `true`.

Source: [`masks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/masks.rs#L215).
