# SVE: lanes per vector with `svcntb`, `svcnth`, `svcntw` and `svcntd`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcntb`

```rust
/// Count the number of 8-bit elements in a vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcntb)
#[target_feature(enable = "sve")]
pub fn svcntb() -> u64;
```

## `svcnth`

```rust
/// Count the number of 16-bit elements in a vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcnth)
#[target_feature(enable = "sve")]
pub fn svcnth() -> u64;
```

## `svcntw`

```rust
/// Count the number of 32-bit elements in a vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcntw)
#[target_feature(enable = "sve")]
pub fn svcntw() -> u64;
```

## `svcntd`

```rust
/// Count the number of 64-bit elements in a vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcntd)
#[target_feature(enable = "sve")]
pub fn svcntd() -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L7109).
