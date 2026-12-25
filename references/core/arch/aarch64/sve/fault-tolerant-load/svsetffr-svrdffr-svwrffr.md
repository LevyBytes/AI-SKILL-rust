# SVE: the first-fault register with `svsetffr`, `svrdffr`, `svrdffr_z` and `svwrffr`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svsetffr`

```rust
/// Initialize the first-fault register to all-true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsetffr)
#[target_feature(enable = "sve")]
pub fn svsetffr();
```

## `svrdffr`

```rust
/// Read FFR, returning predicate of succesfully loaded elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrdffr)
#[target_feature(enable = "sve")]
pub fn svrdffr() -> svbool_t;

/// Read FFR, returning predicate of succesfully loaded elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrdffr_z)
#[target_feature(enable = "sve")]
pub fn svrdffr_z(pg: svbool_t) -> svbool_t;
```

## `svwrffr`

```rust
/// Write to the first-fault register
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svwrffr)
#[target_feature(enable = "sve")]
pub fn svwrffr(op: svbool_t);
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L36731).
