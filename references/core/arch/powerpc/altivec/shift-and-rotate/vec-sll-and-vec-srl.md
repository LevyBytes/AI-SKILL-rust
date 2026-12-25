# AltiVec long shifts: `vec_sll` and `vec_srl`

AltiVec intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_sll`

```rust
/// Vector Shift Left Long
///
/// ## Endian considerations
/// This intrinsic is not endian-neutral, so uses of vec_sll in big-endian
/// code must be rewritten for little-endian targets.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_sll<T, U>(a: T, b: U) -> <T as VectorSll<U>>::Result
where
    T: VectorSll<U>,;
```

## `vec_srl`

```rust
/// Vector Shift Right Long
///
/// ## Endian considerations
/// This intrinsic is not endian-neutral, so uses of vec_srl in big-endian
/// code must be rewritten for little-endian targets.
#[target_feature(enable = "altivec")]
pub unsafe fn vec_srl<T, U>(a: T, b: U) -> <T as VectorSrl<U>>::Result
where
    T: VectorSrl<U>,;
```

Source: [`altivec.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/altivec.rs#L3508).
