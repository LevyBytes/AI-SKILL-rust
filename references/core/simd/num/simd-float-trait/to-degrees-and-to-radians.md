# `SimdFloat`: `to_degrees` and `to_radians`

## `to_degrees`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn to_degrees(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Converts each element from radians to degrees.

## `to_radians`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn to_radians(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Converts each element from degrees to radians.

Source: [`float.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/float.rs#L85).
