# Hardware random numbers of 64 bits: `_rdrand64_step` and `_rdseed64_step`

RDRAND and RDSEED intrinsics, `std::arch::x86_64`. Stable since 1.27.0.

## `rdrand64_step`

```rust
/// Read a hardware generated 64-bit random value and store the result in val.
/// Returns 1 if a random value was generated, and 0 otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_rdrand64_step)
#[target_feature(enable = "rdrand")]
pub fn _rdrand64_step(val: &mut u64) -> i32;
```

## `rdseed64_step`

```rust
/// Read a 64-bit NIST SP800-90B and SP800-90C compliant random value and store
/// in val. Return 1 if a random value was generated, and 0 otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_rdseed64_step)
#[target_feature(enable = "rdseed")]
pub fn _rdseed64_step(val: &mut u64) -> i32;
```

Source: [`rdrand.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/rdrand.rs#L26).
