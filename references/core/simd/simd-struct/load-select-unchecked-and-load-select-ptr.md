# `Simd`: unsafe masked loading with `load_select_unchecked` and `load_select_ptr`

## `load_select_unchecked`

```rust
#[must_use]
pub unsafe fn load_select_unchecked(
    slice: &[T],
    enable: Mask<<T as SimdElement>::Mask, N>,
    or: Self,
) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Reads contiguous elements from `slice`. Each element is read from memory if its
corresponding element in `enable` is `true`.

When the element is disabled, that memory location is not accessed and the corresponding
value from `or` is passed through.

### Safety

Enabled loads must not exceed the length of `slice`.

## `load_select_ptr`

```rust
#[must_use]
pub unsafe fn load_select_ptr(
    ptr: *const T,
    enable: Mask<<T as SimdElement>::Mask, N>,
    or: Self,
) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Reads contiguous elements starting at `ptr`. Each element is read from memory if its
corresponding element in `enable` is `true`.

When the element is disabled, that memory location is not accessed and the corresponding
value from `or` is passed through.

### Safety

Enabled `ptr` elements must be safe to read as if by `core::ptr::read`.

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L431).
