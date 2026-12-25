# SVE: exclusive OR and inversion of predicates with `sveor_b_z` and `svnot_b_z`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `sveor_b`

```rust
/// Bitwise exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/sveor[_b]_z)
#[target_feature(enable = "sve")]
pub fn sveor_b_z(pg: svbool_t, op1: svbool_t, op2: svbool_t) -> svbool_t;
```

## `svnot_b`

```rust
/// Bitwise invert
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnot[_b]_z)
#[target_feature(enable = "sve")]
pub fn svnot_b_z(pg: svbool_t, op: svbool_t) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L10066).
