# SIMD intrinsics: `simd_select` and `simd_select_bitmask`

## `simd_select`

```rust
pub const unsafe fn simd_select<M, T>(mask: M, if_true: T, if_false: T) -> T
```

`std::intrinsics::simd::simd_select`, also `core::intrinsics::simd::simd_select`. Nightly-only: `core_intrinsics`.

Selects elements from a mask.

`T` must be a vector.

`M` must be an integer vector with the same length as `T` (but any element size).

For each element, if the corresponding value in `mask` is `!0`, select the element from
`if_true`.  If the corresponding value in `mask` is `0`, select the element from
`if_false`.

### Safety

`mask` must only contain `0` and `!0`.

## `simd_select_bitmask`

```rust
pub const unsafe fn simd_select_bitmask<M, T>(m: M, yes: T, no: T) -> T
```

`std::intrinsics::simd::simd_select_bitmask`, also `core::intrinsics::simd::simd_select_bitmask`. Nightly-only: `core_intrinsics`.

Selects elements from a bitmask.

`M` must be an unsigned integer or array of `u8`, matching `simd_bitmask`.

`T` must be a vector.

For each element, if the bit in `mask` is `1`, select the element from
`if_true`.  If the corresponding bit in `mask` is `0`, select the element from
`if_false`.
The remaining bits of the mask are ignored.

The bitmask bit order matches `simd_bitmask`.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L643).
