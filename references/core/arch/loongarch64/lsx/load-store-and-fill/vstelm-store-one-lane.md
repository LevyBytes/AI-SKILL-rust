# LSX store of one lane: `lsx_vstelm`

LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vstelm`

```rust
#[target_feature(enable = "lsx")]
pub unsafe fn lsx_vstelm_b(
    a: m128i,
    mem_addr: *mut i8,
    const IMM_S8: i32,
    const IMM4: u32,
);

#[target_feature(enable = "lsx")]
pub unsafe fn lsx_vstelm_h(
    a: m128i,
    mem_addr: *mut i8,
    const IMM_S8: i32,
    const IMM3: u32,
);

#[target_feature(enable = "lsx")]
pub unsafe fn lsx_vstelm_w(
    a: m128i,
    mem_addr: *mut i8,
    const IMM_S8: i32,
    const IMM2: u32,
);

#[target_feature(enable = "lsx")]
pub unsafe fn lsx_vstelm_d(
    a: m128i,
    mem_addr: *mut i8,
    const IMM_S8: i32,
    const IMM1: u32,
);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/generated.rs#L2213).
