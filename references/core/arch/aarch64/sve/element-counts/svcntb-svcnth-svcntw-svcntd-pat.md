# SVE: lanes covered by a pattern with `svcntb_pat`, `svcnth_pat`, `svcntw_pat` and `svcntd_pat`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcntb_pat`

```rust
/// Count the number of 8-bit elements in a vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcntb_pat)
#[target_feature(enable = "sve")]
pub fn svcntb_pat<const PATTERN: svpattern>() -> u64;
```

## `svcnth_pat`

```rust
/// Count the number of 16-bit elements in a vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnth_pat)
#[target_feature(enable = "sve")]
pub fn svcnth_pat<const PATTERN: svpattern>() -> u64;
```

## `svcntw_pat`

```rust
/// Count the number of 32-bit elements in a vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcntw_pat)
#[target_feature(enable = "sve")]
pub fn svcntw_pat<const PATTERN: svpattern>() -> u64;
```

## `svcntd_pat`

```rust
/// Count the number of 64-bit elements in a vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcntd_pat)
#[target_feature(enable = "sve")]
pub fn svcntd_pat<const PATTERN: svpattern>() -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L7146).
