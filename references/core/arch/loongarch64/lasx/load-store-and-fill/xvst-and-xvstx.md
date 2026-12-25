# LASX store: `lasx_xvst` and `lasx_xvstx`

Portable LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvst`

```rust
#[target_feature(enable = "lasx")]
pub unsafe fn lasx_xvst(a: m256i, b: *mut i8, const IMM: i32);
```

## `lasx_xvstx`

```rust
#[target_feature(enable = "lasx")]
pub unsafe fn lasx_xvstx(a: m256i, b: *mut i8, c: i64);
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/portable.rs#L805).
