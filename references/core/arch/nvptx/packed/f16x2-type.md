# NVPTX packed half-precision type: `f16x2`

Vector and register types of `std::arch::nvptx`. Nightly-only: `stdarch_nvptx`.

## `f16x2`

```rust
/// PTX-specific 32-bit wide floating point (f16 x 2) vector type
#[repr(simd)]
pub struct f16x2(/* private fields */);
// Implements Copy, Clone, Debug
```

Source: [`packed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/nvptx/packed.rs#L17).
