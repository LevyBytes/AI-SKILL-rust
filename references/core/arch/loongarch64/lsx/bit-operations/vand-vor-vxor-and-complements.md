# LSX whole-vector logic: `lsx_vand`, `lsx_vandn`, `lsx_vor`, `lsx_vorn`, `lsx_vnor` and `lsx_vxor`

Portable LSX intrinsics, `std::arch::loongarch64`. Nightly-only: `stdarch_loongarch`.

## `lsx_vand`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vand_v(a: m128i, b: m128i) -> m128i;
```

## `lsx_vandn`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vandn_v(a: m128i, b: m128i) -> m128i;
```

## `lsx_vor`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vor_v(a: m128i, b: m128i) -> m128i;
```

## `lsx_vorn`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vorn_v(a: m128i, b: m128i) -> m128i;
```

## `lsx_vnor`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vnor_v(a: m128i, b: m128i) -> m128i;
```

## `lsx_vxor`

```rust
#[target_feature(enable = "lsx")]
pub fn lsx_vxor_v(a: m128i, b: m128i) -> m128i;
```

Source: [`portable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/loongarch64/lsx/portable.rs#L370).
