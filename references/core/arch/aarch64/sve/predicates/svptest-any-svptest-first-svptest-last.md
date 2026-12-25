# SVE: testing a predicate with `svptest_any`, `svptest_first` and `svptest_last`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svptest_any`

```rust
/// Test whether any active element is true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svptest_any)
#[target_feature(enable = "sve")]
pub fn svptest_any(pg: svbool_t, op: svbool_t) -> bool;
```

## `svptest_first`

```rust
/// Test whether first active element is true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svptest_first)
#[target_feature(enable = "sve")]
pub fn svptest_first(pg: svbool_t, op: svbool_t) -> bool;
```

## `svptest_last`

```rust
/// Test whether last active element is true
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svptest_last)
#[target_feature(enable = "sve")]
pub fn svptest_last(pg: svbool_t, op: svbool_t) -> bool;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L31814).
