# SVE: selecting and moving predicates with `svsel_b` and `svmov_b_z`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svsel_b`

```rust
/// Conditionally select elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsel[_b])
#[target_feature(enable = "sve")]
pub fn svsel_b(pg: svbool_t, op1: svbool_t, op2: svbool_t) -> svbool_t;
```

## `svmov_b`

```rust
/// Move
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmov[_b]_z)
#[target_feature(enable = "sve")]
pub fn svmov_b_z(pg: svbool_t, op: svbool_t) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L36362).
