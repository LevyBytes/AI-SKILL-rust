# `SimdUint`: converting lanes with `cast`

## `cast`

```rust
#[must_use]
fn cast<T: SimdCast>(self) -> Self::Cast<T>
```

Required. Nightly-only: `portable_simd`.

Performs elementwise conversion of this vector's elements to another SIMD-valid type.

This follows the semantics of Rust's `as` conversion for casting integers (wrapping to
other integer types, and saturating to float types).

## `Cast`

```rust
type Cast<T: SimdElement>
```

Required. Nightly-only: `portable_simd`.

A SIMD vector with a different element type.

Source: [`uint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/uint.rs#L16).
