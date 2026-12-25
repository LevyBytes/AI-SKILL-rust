# SVE: all-true, patterned and all-false predicates with `svptrue`, `svptrue_pat` and `svpfalse_b`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svptrue`

```rust
/// Set predicate elements to true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svptrue_b8)
#[target_feature(enable = "sve")]
pub fn svptrue_b8() -> svbool_t;

/// Set predicate elements to true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svptrue_b16)
#[target_feature(enable = "sve")]
pub fn svptrue_b16() -> svbool_t;

/// Set predicate elements to true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svptrue_b32)
#[target_feature(enable = "sve")]
pub fn svptrue_b32() -> svbool_t;

/// Set predicate elements to true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svptrue_b64)
#[target_feature(enable = "sve")]
pub fn svptrue_b64() -> svbool_t;
```

## `svptrue_pat`

```rust
/// Set predicate elements to true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svptrue_pat_b8)
#[target_feature(enable = "sve")]
pub fn svptrue_pat_b8<const PATTERN: svpattern>() -> svbool_t;

/// Set predicate elements to true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svptrue_pat_b16)
#[target_feature(enable = "sve")]
pub fn svptrue_pat_b16<const PATTERN: svpattern>() -> svbool_t;

/// Set predicate elements to true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svptrue_pat_b32)
#[target_feature(enable = "sve")]
pub fn svptrue_pat_b32<const PATTERN: svpattern>() -> svbool_t;

/// Set predicate elements to true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svptrue_pat_b64)
#[target_feature(enable = "sve")]
pub fn svptrue_pat_b64<const PATTERN: svpattern>() -> svbool_t;
```

## `svpfalse_b`

```rust
/// Set all predicate elements to false
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svpfalse[_b])
#[target_feature(enable = "sve")]
pub fn svpfalse_b() -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L31862).
