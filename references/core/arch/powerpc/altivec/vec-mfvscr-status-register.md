# AltiVec status and control register: `vec_mfvscr`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_mfvscr`

```rust
/// Move From Vector Status and Control Register.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_mfvscr() -> vector_unsigned_short;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L4106).
