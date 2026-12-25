# `SimdMutPtr`: `cast` and `cast_const` with `CastPtr` and `ConstPtr`

## `cast`

```rust
fn cast<T>(self) -> Self::CastPtr<T>
```

Required. Nightly-only: `portable_simd`.

Casts to a pointer of another type.

Equivalent to calling [`pointer::cast`](../../../primitive-types/pointer-type/casting/cast-and-try-cast-aligned.md) on each element.

## `CastPtr`

```rust
type CastPtr<T>
```

Required. Nightly-only: `portable_simd`.

Vector of const pointers with the same number of elements.

## `cast_const`

```rust
fn cast_const(self) -> Self::ConstPtr
```

Required. Nightly-only: `portable_simd`.

Changes constness without changing the type.

Equivalent to calling [`pointer::cast_const`](../../../primitive-types/pointer-type/casting/cast-mut-and-cast-const.md#cast_const) on each element.

## `ConstPtr`

```rust
type ConstPtr
```

Required. Nightly-only: `portable_simd`.

Vector of constant pointers to the same type.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/ptr/mut_ptr.rs#L26).
