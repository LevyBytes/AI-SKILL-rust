# SVE: stepping through active lanes with `svpfirst_b` and `svpnext`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svpfirst_b`

```rust
/// Set the first active predicate element to true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpfirst[_b])
#[target_feature(enable = "sve")]
pub fn svpfirst_b(pg: svbool_t, op: svbool_t) -> svbool_t;
```

## `svpnext`

```rust
/// Find next active predicate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpnext_b8)
#[target_feature(enable = "sve")]
pub fn svpnext_b8(pg: svbool_t, op: svbool_t) -> svbool_t;

/// Find next active predicate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpnext_b16)
#[target_feature(enable = "sve")]
pub fn svpnext_b16(pg: svbool_t, op: svbool_t) -> svbool_t;

/// Find next active predicate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpnext_b32)
#[target_feature(enable = "sve")]
pub fn svpnext_b32(pg: svbool_t, op: svbool_t) -> svbool_t;

/// Find next active predicate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpnext_b64)
#[target_feature(enable = "sve")]
pub fn svpnext_b64(pg: svbool_t, op: svbool_t) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L30865).
