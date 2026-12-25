# AltiVec conversion between float and integer: `vec_ctf`, `vec_cts` and `vec_ctu`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_ctf`

```rust
/// Vector Convert to Floating-Point
#[target_feature(enable = "altivec")]
pub unsafe fn vec_ctf<const IMM5: i32, T>(a: T) -> vector_float
where
    T: VectorCtf,;
```

## `vec_cts`

```rust
/// Vector Convert to Signed Integer
#[target_feature(enable = "altivec")]
pub unsafe fn vec_cts<const IMM5: i32>(a: vector_float) -> vector_signed_int;
```

## `vec_ctu`

```rust
/// Vector Convert to Unsigned Integer
#[target_feature(enable = "altivec")]
pub unsafe fn vec_ctu<const IMM5: i32>(a: vector_float) -> vector_unsigned_int;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4149).
