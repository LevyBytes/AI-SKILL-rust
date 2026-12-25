# WebAssembly scalar square root: `f32_sqrt` and `f64_sqrt`

Scalar WebAssembly intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Nightly-only: `wasm_numeric_instr` unless an entry says otherwise.

## `f32_sqrt`

```rust
/// Generates the [`f32.sqrt`] instruction, returning the square root of the number `a`.
///
/// This method is useful when targeting `no_std` and is equivalent to [`std::f32::sqrt()`].
///
/// [`std::f32::sqrt()`]: https://doc.rust-lang.org/std/primitive.f32.html#method.sqrt
/// [`f32.sqrt`]: https://webassembly.github.io/spec/core/syntax/instructions.html#syntax-instr-numeric
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn f32_sqrt(a: f32) -> f32;
```

## `f64_sqrt`

```rust
/// Generates the [`f64.sqrt`] instruction, returning the square root of the number `a`.
///
/// This method is useful when targeting `no_std` and is equivalent to [`std::f64::sqrt()`].
///
/// [`std::f64::sqrt()`]: https://doc.rust-lang.org/std/primitive.f64.html#method.sqrt
/// [`f64.sqrt`]: https://webassembly.github.io/spec/core/syntax/instructions.html#syntax-instr-numeric
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn f64_sqrt(a: f64) -> f64;
```

Source: [`wasm32`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/mod.rs#L102).
