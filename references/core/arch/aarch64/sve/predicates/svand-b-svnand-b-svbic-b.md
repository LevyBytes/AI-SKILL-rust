# SVE: AND, NAND and AND NOT of predicates with `svand_b_z`, `svnand_b_z` and `svbic_b_z`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svand_b`

```rust
/// Bitwise AND
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svand[_b]_z)
#[target_feature(enable = "sve")]
pub fn svand_b_z(pg: svbool_t, op1: svbool_t, op2: svbool_t) -> svbool_t;
```

## `svnand_b`

```rust
/// Bitwise NAND
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnand[_b]_z)
#[target_feature(enable = "sve")]
pub fn svnand_b_z(pg: svbool_t, op1: svbool_t, op2: svbool_t) -> svbool_t;
```

## `svbic_b`

```rust
/// Bitwise clear
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbic[_b]_z)
#[target_feature(enable = "sve")]
pub fn svbic_b_z(pg: svbool_t, op1: svbool_t, op2: svbool_t) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L1845).
