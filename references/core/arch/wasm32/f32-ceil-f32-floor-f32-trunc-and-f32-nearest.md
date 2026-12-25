# WebAssembly rounding of an `f32`: `f32_ceil`, `f32_floor`, `f32_trunc` and `f32_nearest`

Scalar WebAssembly intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Nightly-only: `wasm_numeric_instr` unless an entry says otherwise.

## `f32_ceil`

```rust
/// Generates the [`f32.ceil`] instruction, returning the smallest integer greater than or equal to `a`.
///
/// This method is useful when targeting `no_std` and is equivalent to [`std::f32::ceil()`].
///
/// [`std::f32::ceil()`]: https://doc.rust-lang.org/std/primitive.f32.html#method.ceil
/// [`f32.ceil`]: https://webassembly.github.io/spec/core/syntax/instructions.html#syntax-instr-numeric
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn f32_ceil(a: f32) -> f32;
```

## `f32_floor`

```rust
/// Generates the [`f32.floor`] instruction, returning the largest integer less than or equal to `a`.
///
/// This method is useful when targeting `no_std` and is equivalent to [`std::f32::floor()`].
///
/// [`std::f32::floor()`]: https://doc.rust-lang.org/std/primitive.f32.html#method.floor
/// [`f32.floor`]: https://webassembly.github.io/spec/core/syntax/instructions.html#syntax-instr-numeric
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn f32_floor(a: f32) -> f32;
```

## `f32_trunc`

```rust
/// Generates the [`f32.trunc`] instruction, roundinging to the nearest integer towards zero.
///
/// This method is useful when targeting `no_std` and is equivalent to [`std::f32::trunc()`].
///
/// [`std::f32::trunc()`]: https://doc.rust-lang.org/std/primitive.f32.html#method.trunc
/// [`f32.trunc`]: https://webassembly.github.io/spec/core/syntax/instructions.html#syntax-instr-numeric
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn f32_trunc(a: f32) -> f32;
```

## `f32_nearest`

```rust
/// Generates the [`f32.nearest`] instruction, roundinging to the nearest integer. Rounds half-way
/// cases to the number with an even least significant digit.
///
/// This method is useful when targeting `no_std` and is equivalent to [`std::f32::round_ties_even()`].
///
/// [`std::f32::round_ties_even()`]: https://doc.rust-lang.org/std/primitive.f32.html#method.round_ties_even
/// [`f32.nearest`]: https://webassembly.github.io/spec/core/syntax/instructions.html#syntax-instr-numeric
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn f32_nearest(a: f32) -> f32;
```

Source: [`wasm32`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/mod.rs#L45).
