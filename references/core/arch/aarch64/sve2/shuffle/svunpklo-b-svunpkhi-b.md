# SVE2: unpacking half of a predicate with `svunpklo_b` and `svunpkhi_b`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svunpklo_b`

```rust
/// Unpack and extend low half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpklo[_b])
#[target_feature(enable = "sve,sve2")]
pub fn svunpklo_b(op: svbool_t) -> svbool_t;
```

## `svunpkhi_b`

```rust
/// Unpack and extend high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpkhi[_b])
#[target_feature(enable = "sve,sve2")]
pub fn svunpkhi_b(op: svbool_t) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L22572).
