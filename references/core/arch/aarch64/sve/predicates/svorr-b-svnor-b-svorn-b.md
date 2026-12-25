# SVE: OR, NOR and OR NOT of predicates with `svorr_b_z`, `svnor_b_z` and `svorn_b_z`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svorr_b`

```rust
/// Bitwise inclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svorr[_b]_z)
#[target_feature(enable = "sve")]
pub fn svorr_b_z(pg: svbool_t, op1: svbool_t, op2: svbool_t) -> svbool_t;
```

## `svnor_b`

```rust
/// Bitwise NOR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnor[_b]_z)
#[target_feature(enable = "sve")]
pub fn svnor_b_z(pg: svbool_t, op1: svbool_t, op2: svbool_t) -> svbool_t;
```

## `svorn_b`

```rust
/// Bitwise inclusive OR, inverting second argument
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svorn[_b]_z)
#[target_feature(enable = "sve")]
pub fn svorn_b_z(pg: svbool_t, op1: svbool_t, op2: svbool_t) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L30305).
