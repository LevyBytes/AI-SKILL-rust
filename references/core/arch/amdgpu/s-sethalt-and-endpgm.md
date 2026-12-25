# AMD GPU ending execution: `endpgm` and `s_sethalt`

AMD GPU intrinsics, `std::arch::amdgpu`. Nightly-only: `stdarch_amdgpu`.

## `s_sethalt`

```rust
/// Stop execution of the kernel.
///
/// This usually signals an error state.
///
/// This intrinsic does not behave like a normal function call; it is a "[convergent]" operation and as such has non-standard control-flow effects which need special treatment by the language.
/// Rust currently does not properly support convergent operations.
/// This operation is hence provided on a best-effort basis.
/// Using it may result in incorrect code under some circumstances.
///
/// [convergent]: https://llvm.org/docs/ConvergentOperations.html
pub fn s_sethalt<const VALUE: u32>() -> !;
```

## `endpgm`

```rust
/// Stop execution of the wavefront.
///
/// This usually signals the end of a successful execution.
///
/// This intrinsic does not behave like a normal function call; it is a "[convergent]" operation and as such has non-standard control-flow effects which need special treatment by the language.
/// Rust currently does not properly support convergent operations.
/// This operation is hence provided on a best-effort basis.
/// Using it may result in incorrect code under some circumstances.
///
/// [convergent]: https://llvm.org/docs/ConvergentOperations.html
pub fn endpgm() -> !;
```

Source: [`amdgpu`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/amdgpu/mod.rs#L390).
