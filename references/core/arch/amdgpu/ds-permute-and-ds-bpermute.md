# AMD GPU scatter and gather across a wavefront: `ds_permute` and `ds_bpermute`

AMD GPU intrinsics, `std::arch::amdgpu`. Nightly-only: `stdarch_amdgpu`.

## `ds_permute`

```rust
/// Scatter data across all lanes in a wavefront.
///
/// Writes `value` to the lane `lane`.
///
/// Reading from inactive lanes returns `0`.
/// In case multiple values get written to the same `lane`, the value from the source lane with the higher index is taken.
///
/// This intrinsic does not behave like a normal function call; it is a "[convergent]" operation and as such has non-standard control-flow effects which need special treatment by the language.
/// Rust currently does not properly support convergent operations.
/// This operation is hence provided on a best-effort basis.
/// Using it may result in incorrect code under some circumstances.
///
/// [convergent]: https://llvm.org/docs/ConvergentOperations.html
pub unsafe fn ds_permute(lane: u32, value: u32) -> u32;
```

## `ds_bpermute`

```rust
/// Gather data across all lanes in a wavefront.
///
/// Returns the `value` given to `ds_permute` by lane `lane`.
///
/// Reading from inactive lanes returns `0`.
///
/// This intrinsic does not behave like a normal function call; it is a "[convergent]" operation and as such has non-standard control-flow effects which need special treatment by the language.
/// Rust currently does not properly support convergent operations.
/// This operation is hence provided on a best-effort basis.
/// Using it may result in incorrect code under some circumstances.
///
/// [convergent]: https://llvm.org/docs/ConvergentOperations.html
pub unsafe fn ds_bpermute(lane: u32, value: u32) -> u32;
```

Source: [`amdgpu`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/amdgpu/mod.rs#L713).
