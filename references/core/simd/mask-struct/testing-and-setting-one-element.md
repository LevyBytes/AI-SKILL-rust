# `Mask`: `test`, `test_unchecked`, `set` and `set_unchecked`

## `test`

```rust
#[must_use = "method returns a new bool and does not mutate the original value"]
pub fn test(&self, index: usize) -> bool
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Tests the value of the specified element.

### Panics

Panics if `index` is greater than or equal to the number of elements in the vector.

## `test_unchecked`

```rust
#[must_use = "method returns a new bool and does not mutate the original value"]
pub unsafe fn test_unchecked(&self, index: usize) -> bool
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Tests the value of the specified element.

### Safety

`index` must be less than `self.len()`.

## `set`

```rust
pub fn set(&mut self, index: usize, value: bool)
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Sets the value of the specified element.

### Panics

Panics if `index` is greater than or equal to the number of elements in the vector.

## `set_unchecked`

```rust
pub unsafe fn set_unchecked(&mut self, index: usize, value: bool)
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`.

Sets the value of the specified element.

### Safety

`index` must be less than `self.len()`.

Source: [`masks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/masks.rs#L255).
