# SIMD intrinsics: `simd_masked_load` and `simd_masked_store`

## `simd_masked_load`

```rust
pub const unsafe fn simd_masked_load<V, U, T, const ALIGN: SimdAlign>(
    mask: V,
    ptr: U,
    val: T,
) -> T
```

`std::intrinsics::simd::simd_masked_load`, also `core::intrinsics::simd::simd_masked_load`. Nightly-only: `core_intrinsics`.

Reads a vector of pointers.

`T` must be a vector.

`U` must be a pointer to the element type of `T`

`V` must be a vector of integers with the same length as `T` (but any element size).

For each element, if the corresponding value in `mask` is `!0`, read the corresponding
pointer offset from `ptr`.
The first element is loaded from `ptr`, the second from `ptr.wrapping_offset(1)` and so on.
Otherwise if the corresponding value in `mask` is `0`, return the corresponding value from
`val`.

### Safety

`ptr` must be aligned according to the `ALIGN` parameter, see [`SimdAlign`](simd-align-enum.md) for details.

Each pointer offset from `ptr` whose corresponding value in `mask` is `!0` must be readable as if
by [`ptr::read`](../../ptr/read-function.md).

`mask` must only contain `0` or `!0` values.

## `simd_masked_store`

```rust
pub const unsafe fn simd_masked_store<V, U, T, const ALIGN: SimdAlign>(
    mask: V,
    ptr: U,
    val: T,
)
```

`std::intrinsics::simd::simd_masked_store`, also `core::intrinsics::simd::simd_masked_store`. Nightly-only: `core_intrinsics`.

Writes to a vector of pointers.

`T` must be a vector.

`U` must be a pointer to the element type of `T`

`V` must be a vector of integers with the same length as `T` (but any element size).

For each element, if the corresponding value in `mask` is `!0`, write the corresponding
value in `val` to the pointer offset from `ptr`.
The first element is written to `ptr`, the second to `ptr.wrapping_offset(1)` and so on.
Otherwise if the corresponding value in `mask` is `0`, do nothing.

### Safety

`ptr` must be aligned according to the `ALIGN` parameter, see [`SimdAlign`](simd-align-enum.md) for details.

Each pointer offset from `ptr` whose corresponding value in `mask` is `!0` must be writable as if
by [`ptr::write`](../../ptr/write-function.md).

`mask` must only contain `0` or `!0` values.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L442).
