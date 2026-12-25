# HVX 128-byte types `HvxVector`, `HvxVectorPair` and `HvxVectorPred`

Vector and register types of `std::arch::hexagon::v128`. Nightly-only: `stdarch_hexagon`.

## `HvxVector`, `HvxVectorPair` and `HvxVectorPred`

```rust
/// HVX vector type (1024 bits / 128 bytes)
///
/// This type represents a single HVX vector register containing 32 x 32-bit values.
#[repr(simd)]
pub struct HvxVector(/* private fields */);
// Implements Copy, Clone, Debug

/// HVX vector pair type (2048 bits / 256 bytes)
///
/// This type represents a pair of HVX vector registers, often used for
/// operations that produce double-width results.
#[repr(simd)]
pub struct HvxVectorPair(/* private fields */);
// Implements Copy, Clone, Debug

/// HVX vector predicate type (1024 bits / 128 bytes)
///
/// This type represents a predicate vector used for conditional operations.
/// Each bit corresponds to a lane in the vector.
#[repr(simd)]
pub struct HvxVectorPred(/* private fields */);
// Implements Copy, Clone, Debug
```

Source: [`v128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v128.rs#L55).
