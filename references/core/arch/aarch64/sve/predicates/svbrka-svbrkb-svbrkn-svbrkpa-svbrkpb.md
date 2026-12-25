# SVE: ending a predicate at a condition with `svbrka_b`, `svbrkb_b`, `svbrkn_b`, `svbrkpa_b` and `svbrkpb_b`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svbrka_b`

```rust
/// Break after first true condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbrka[_b]_m)
#[target_feature(enable = "sve")]
pub fn svbrka_b_m(inactive: svbool_t, pg: svbool_t, op: svbool_t) -> svbool_t;

/// Break after first true condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbrka[_b]_z)
#[target_feature(enable = "sve")]
pub fn svbrka_b_z(pg: svbool_t, op: svbool_t) -> svbool_t;
```

## `svbrkb_b`

```rust
/// Break before first true condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbrkb[_b]_m)
#[target_feature(enable = "sve")]
pub fn svbrkb_b_m(inactive: svbool_t, pg: svbool_t, op: svbool_t) -> svbool_t;

/// Break before first true condition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbrkb[_b]_z)
#[target_feature(enable = "sve")]
pub fn svbrkb_b_z(pg: svbool_t, op: svbool_t) -> svbool_t;
```

## `svbrkn_b`

```rust
/// Propagate break to next partition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbrkn[_b]_z)
#[target_feature(enable = "sve")]
pub fn svbrkn_b_z(pg: svbool_t, op1: svbool_t, op2: svbool_t) -> svbool_t;
```

## `svbrkpa_b`

```rust
/// Break after first true condition, propagating from previous partition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbrkpa[_b]_z)
#[target_feature(enable = "sve")]
pub fn svbrkpa_b_z(pg: svbool_t, op1: svbool_t, op2: svbool_t) -> svbool_t;
```

## `svbrkpb_b`

```rust
/// Break before first true condition, propagating from previous partition
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svbrkpb[_b]_z)
#[target_feature(enable = "sve")]
pub fn svbrkpb_b_z(pg: svbool_t, op1: svbool_t, op2: svbool_t) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L3398).
