# AMD GPU static shared memory size: `groupstaticsize`

AMD GPU intrinsics, `std::arch::amdgpu`. Nightly-only: `stdarch_amdgpu`.

## `groupstaticsize`

```rust
/// Returns the size of statically allocated shared memory for this program in bytes.
pub fn groupstaticsize() -> u32;
```

Source: [`amdgpu`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/amdgpu/mod.rs#L225).
