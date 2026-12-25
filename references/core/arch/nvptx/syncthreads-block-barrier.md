# NVPTX barrier for a thread block: `_syncthreads`

NVPTX intrinsics, `std::arch::nvptx`. Nightly-only: `stdarch_nvptx`.

## `_syncthreads`

```rust
/// Synchronizes all threads in the block.
///
/// This intrinsic does not behave like a normal function call; it is a "[convergent]" operation and as such has non-standard control-flow effects which need special treatment by the language.
/// Rust currently does not properly support convergent operations.
/// This operation is hence provided on a best-effort basis.
/// Using it may result in incorrect code under some circumstances.
///
/// [convergent]: https://llvm.org/docs/ConvergentOperations.html
pub unsafe fn _syncthreads();
```

Source: [`nvptx`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/nvptx/mod.rs#L56).
