# Hardware random numbers of 16 and 32 bits: `_rdrand16_step`, `_rdrand32_step`, `_rdseed16_step` and `_rdseed32_step`

RDRAND and RDSEED intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0.

## `rdrand16_step`

```rust
/// Read a hardware generated 16-bit random value and store the result in val.
/// Returns 1 if a random value was generated, and 0 otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_rdrand16_step)
#[target_feature(enable = "rdrand")]
pub fn _rdrand16_step(val: &mut u16) -> i32;
```

## `rdrand32_step`

```rust
/// Read a hardware generated 32-bit random value and store the result in val.
/// Returns 1 if a random value was generated, and 0 otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_rdrand32_step)
#[target_feature(enable = "rdrand")]
pub fn _rdrand32_step(val: &mut u32) -> i32;
```

## `rdseed16_step`

```rust
/// Read a 16-bit NIST SP800-90B and SP800-90C compliant random value and store
/// in val. Return 1 if a random value was generated, and 0 otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_rdseed16_step)
#[target_feature(enable = "rdseed")]
pub fn _rdseed16_step(val: &mut u16) -> i32;
```

## `rdseed32_step`

```rust
/// Read a 32-bit NIST SP800-90B and SP800-90C compliant random value and store
/// in val. Return 1 if a random value was generated, and 0 otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_rdseed32_step)
#[target_feature(enable = "rdseed")]
pub fn _rdseed32_step(val: &mut u32) -> i32;
```

Source: [`rdrand.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/rdrand.rs#L29).
