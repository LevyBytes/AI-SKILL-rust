# SIMD intrinsics: `simd_gather` and `simd_scatter`

## `simd_gather`

```rust
pub const unsafe fn simd_gather<T, U, V>(val: T, ptr: U, mask: V) -> T
```

`std::intrinsics::simd::simd_gather`, also `core::intrinsics::simd::simd_gather`. Nightly-only: `core_intrinsics`.

Reads a vector of pointers.

`T` must be a vector.

`U` must be a vector of pointers to the element type of `T`, with the same length as `T`.

`V` must be a vector of integers with the same length as `T` (but any element size).

For each pointer in `ptr`, if the corresponding value in `mask` is `!0`, read the pointer.
Otherwise if the corresponding value in `mask` is `0`, return the corresponding value from
`val`.

### Safety

Each pointer in `ptr` whose corresponding value in `mask` is `!0` must be readable as if by
[`ptr::read`](../../ptr/read-function.md) (e.g. aligned to the element type).

`mask` must only contain `0` or `!0` values.

## `simd_scatter`

```rust
pub const unsafe fn simd_scatter<T, U, V>(val: T, ptr: U, mask: V)
```

`std::intrinsics::simd::simd_scatter`, also `core::intrinsics::simd::simd_scatter`. Nightly-only: `core_intrinsics`.

Writes to a vector of pointers.

`T` must be a vector.

`U` must be a vector of pointers to the element type of `T`, with the same length as `T`.

`V` must be a vector of integers with the same length as `T` (but any element size).

For each pointer in `ptr`, if the corresponding value in `mask` is `!0`, write the
corresponding value in `val` to the pointer.
Otherwise if the corresponding value in `mask` is `0`, do nothing.

The stores happen in left-to-right order.
(This is relevant in case two of the stores overlap.)

### Safety

Each pointer in `ptr` whose corresponding value in `mask` is `!0` must be writable as if by
[`ptr::write`](../../ptr/write-function.md) (e.g. aligned to the element type).

`mask` must only contain `0` or `!0` values.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L380).
