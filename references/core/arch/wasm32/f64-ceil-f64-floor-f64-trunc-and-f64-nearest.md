# WebAssembly rounding of an `f64`: `f64_ceil`, `f64_floor`, `f64_trunc` and `f64_nearest`

Scalar WebAssembly intrinsics, `std::arch::wasm32` and `wasm64`, `wasm`. Nightly-only: `wasm_numeric_instr` unless an entry says otherwise.

## `f64_ceil`

```rust
/// Generates the [`f64.ceil`] instruction, returning the smallest integer greater than or equal to `a`.
///
/// This method is useful when targeting `no_std` and is equivalent to [`std::f64::ceil()`].
///
/// [`std::f64::ceil()`]: https://doc.rust-lang.org/std/primitive.f64.html#method.ceil
/// [`f64.ceil`]: https://webassembly.github.io/spec/core/syntax/instructions.html#syntax-instr-numeric
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn f64_ceil(a: f64) -> f64;
```

## `f64_floor`

```rust
/// Generates the [`f64.floor`] instruction, returning the largest integer less than or equal to `a`.
///
/// This method is useful when targeting `no_std` and is equivalent to [`std::f64::floor()`].
///
/// [`std::f64::floor()`]: https://doc.rust-lang.org/std/primitive.f64.html#method.floor
/// [`f64.floor`]: https://webassembly.github.io/spec/core/syntax/instructions.html#syntax-instr-numeric
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn f64_floor(a: f64) -> f64;
```

## `f64_trunc`

```rust
/// Generates the [`f64.trunc`] instruction, roundinging to the nearest integer towards zero.
///
/// This method is useful when targeting `no_std` and is equivalent to [`std::f64::trunc()`].
///
/// [`std::f64::trunc()`]: https://doc.rust-lang.org/std/primitive.f64.html#method.trunc
/// [`f64.trunc`]: https://webassembly.github.io/spec/core/syntax/instructions.html#syntax-instr-numeric
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn f64_trunc(a: f64) -> f64;
```

## `f64_nearest`

```rust
/// Generates the [`f64.nearest`] instruction, roundinging to the nearest integer. Rounds half-way
/// cases to the number with an even least significant digit.
///
/// This method is useful when targeting `no_std` and is equivalent to [`std::f64::round_ties_even()`].
///
/// [`std::f64::round_ties_even()`]: https://doc.rust-lang.org/std/primitive.f64.html#method.round_ties_even
/// [`f64.nearest`]: https://webassembly.github.io/spec/core/syntax/instructions.html#syntax-instr-numeric
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn f64_nearest(a: f64) -> f64;
```

Source: [`wasm32`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/wasm32/mod.rs#L116).
