# SVE tuples: `sve_tuple_get` and `sve_tuple_set`

## `sve_tuple_get`

```rust
pub unsafe fn sve_tuple_get<SVecTup, SVec, const IDX: i32>(tuple: SVecTup) -> SVec
```

`std::intrinsics::simd::scalable::sve_tuple_get`, also `core::intrinsics::simd::scalable::sve_tuple_get`. Nightly-only: `core_intrinsics`.

Get one vector from a tuple of vectors.

`SVecTup` must be a scalable vector tuple (`#[rustc_scalable_vector]`) and `SVec` must be a
scalable vector (`#[rustc_scalable_vector(N)]`). `SVecTup` must be a tuple of vectors of
type `SVec`.

Corresponds to Clang's `__builtin_sve_svget*` builtins.

### Safety

`IDX` must be in-bounds of the tuple.

## `sve_tuple_set`

```rust
pub unsafe fn sve_tuple_set<SVecTup, SVec, const IDX: i32>(
    tuple: SVecTup,
    x: SVec,
) -> SVecTup
```

`std::intrinsics::simd::scalable::sve_tuple_set`, also `core::intrinsics::simd::scalable::sve_tuple_set`. Nightly-only: `core_intrinsics`.

Change one vector in a tuple of vectors.

`SVecTup` must be a scalable vector tuple (`#[rustc_scalable_vector]`) and `SVec` must be a
scalable vector (`#[rustc_scalable_vector(N)]`). `SVecTup` must be a tuple of vectors of
type `SVec`.

Corresponds to Clang's `__builtin_sve_svset*` builtins.

### Safety

`IDX` must be in-bounds of the tuple.

Source: [`scalable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/scalable.rs#L51).
