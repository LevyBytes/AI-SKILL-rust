# LASX store of one lane: `lasx_xvstelm`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvstelm`

```rust
#[target_feature(enable = "lasx")]
pub unsafe fn lasx_xvstelm_b(
    a: m256i,
    mem_addr: *mut i8,
    const IMM_S8: i32,
    const IMM4: u32,
);

#[target_feature(enable = "lasx")]
pub unsafe fn lasx_xvstelm_h(
    a: m256i,
    mem_addr: *mut i8,
    const IMM_S8: i32,
    const IMM3: u32,
);

#[target_feature(enable = "lasx")]
pub unsafe fn lasx_xvstelm_w(
    a: m256i,
    mem_addr: *mut i8,
    const IMM_S8: i32,
    const IMM2: u32,
);

#[target_feature(enable = "lasx")]
pub unsafe fn lasx_xvstelm_d(
    a: m256i,
    mem_addr: *mut i8,
    const IMM_S8: i32,
    const IMM1: u32,
);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L2318).
