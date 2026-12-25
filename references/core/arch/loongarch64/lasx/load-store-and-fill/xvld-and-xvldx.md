# LASX load: `lasx_xvld` and `lasx_xvldx`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvld`

```rust
#[target_feature(enable = "lasx")]
pub unsafe fn lasx_xvld(a: *const i8, const IMM: i32) -> m256i;
```

## `lasx_xvldx`

```rust
#[target_feature(enable = "lasx")]
pub unsafe fn lasx_xvldx(a: *const i8, b: i64) -> m256i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L628).
