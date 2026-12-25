# SVE tuples: `sve_tuple_create2`, `sve_tuple_create3` and `sve_tuple_create4`

## `sve_tuple_create2`

```rust
pub unsafe fn sve_tuple_create2<SVec, SVecTup>(x0: SVec, x1: SVec) -> SVecTup
```

`std::intrinsics::simd::scalable::sve_tuple_create2`, also `core::intrinsics::simd::scalable::sve_tuple_create2`. Nightly-only: `core_intrinsics`.

Create a tuple of two vectors.

`SVecTup` must be a scalable vector tuple (`#[rustc_scalable_vector]`) and `SVec` must be a
scalable vector (`#[rustc_scalable_vector(N)]`). `SVecTup` must be a tuple of vectors of
type `SVec`.

Corresponds to Clang's `__builtin_sve_svcreate2*` builtins.

## `sve_tuple_create3`

```rust
pub unsafe fn sve_tuple_create3<SVec, SVecTup>(x0: SVec, x1: SVec, x2: SVec) -> SVecTup
```

`std::intrinsics::simd::scalable::sve_tuple_create3`, also `core::intrinsics::simd::scalable::sve_tuple_create3`. Nightly-only: `core_intrinsics`.

Create a tuple of three vectors.

`SVecTup` must be a scalable vector tuple (`#[rustc_scalable_vector]`) and `SVec` must be a
scalable vector (`#[rustc_scalable_vector(N)]`). `SVecTup` must be a tuple of vectors of
type `SVec`.

Corresponds to Clang's `__builtin_sve_svcreate3*` builtins.

## `sve_tuple_create4`

```rust
pub unsafe fn sve_tuple_create4<SVec, SVecTup>(
    x0: SVec,
    x1: SVec,
    x2: SVec,
    x3: SVec,
) -> SVecTup
```

`std::intrinsics::simd::scalable::sve_tuple_create4`, also `core::intrinsics::simd::scalable::sve_tuple_create4`. Nightly-only: `core_intrinsics`.

Create a tuple of four vectors.

`SVecTup` must be a scalable vector tuple (`#[rustc_scalable_vector]`) and `SVec` must be a
scalable vector (`#[rustc_scalable_vector(N)]`). `SVecTup` must be a tuple of vectors of
type `SVec`.

Corresponds to Clang's `__builtin_sve_svcreate4*` builtins.

Source: [`scalable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/scalable.rs#L14).
