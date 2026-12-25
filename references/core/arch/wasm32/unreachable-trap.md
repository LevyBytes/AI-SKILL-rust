# WebAssembly trap: `unreachable`

Scalar WebAssembly intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Nightly-only: `wasm_numeric_instr` unless an entry says otherwise.

## `unreachable`

```rust
/// Generates the [`unreachable`] instruction, which causes an unconditional [trap].
///
/// This function is safe to call and immediately aborts the execution.
///
/// [`unreachable`]: https://webassembly.github.io/spec/core/syntax/instructions.html#syntax-instr-control
/// [trap]: https://webassembly.github.io/spec/core/intro/overview.html#trap
// Stable since 1.37.0
pub fn unreachable() -> !;
```

Source: [`wasm32`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/mod.rs#L31).
