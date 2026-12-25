# LASX rounding arithmetic shift right: `lasx_xvsrar` and `lasx_xvsrari`

LASX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lasx_xvsrar`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvsrar_b(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrar_h(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrar_w(a: m256i, b: m256i) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrar_d(a: m256i, b: m256i) -> m256i;
```

## `lasx_xvsrari`

```rust
#[target_feature(enable = "lasx")]
pub fn lasx_xvsrari_b(a: m256i, const IMM3: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrari_h(a: m256i, const IMM4: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrari_w(a: m256i, const IMM5: u32) -> m256i;

#[target_feature(enable = "lasx")]
pub fn lasx_xvsrari_d(a: m256i, const IMM6: u32) -> m256i;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lasx/generated.rs#L913).
