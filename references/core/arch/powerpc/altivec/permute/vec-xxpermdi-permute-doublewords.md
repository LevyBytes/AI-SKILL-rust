# VSX doubleword permute: `vec_xxpermdi`

VSX intrinsics, `std::arch::powerpc` and `powerpc64`. Nightly-only: `stdarch_powerpc`.

## `vec_xxpermdi`

```rust
/// Vector permute.
#[target_feature(enable = "vsx")]
pub unsafe fn vec_xxpermdi<T, const DM: i32>(a: T, b: T) -> T
where
    T: VectorPermDI,;
```

Source: [`vsx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/powerpc/vsx.rs#L181).
