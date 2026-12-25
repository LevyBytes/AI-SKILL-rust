# AltiVec bounds checks: `vec_cmpb`, `vec_all_in` and `vec_any_out`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_cmpb`

```rust
/// Vector cmpb.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_cmpb(a: vector_float, b: vector_float) -> vector_signed_int;
```

## `vec_all_in`

```rust
/// Vector All In
#[target_feature(enable = "altivec")]
pub unsafe fn vec_all_in(a: vector_float, b: vector_float) -> bool;
```

## `vec_any_out`

```rust
/// Any Element Out of Bounds
#[target_feature(enable = "altivec")]
pub unsafe fn vec_any_out(a: vector_float) -> bool;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3816).
