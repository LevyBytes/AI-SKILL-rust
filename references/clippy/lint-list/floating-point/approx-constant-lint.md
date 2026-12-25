# `clippy::approx_constant` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: the approximate of a known float constant (in `std::fXX::consts`)

## What it does

Checks for floating point literals that approximate
constants which are defined in
[`std::f32::consts`](../../../core/f32/consts/pi-tau-and-fractions-of-pi.md)
or
[`std::f64::consts`](../../../core/f64/consts/pi-tau-and-fractions-of-pi.md),
respectively, suggesting to use the predefined constant.

## Why is this bad?

Usually, the definition in the standard library is more
precise than what people come up with. If you find that your definition is
actually more precise, please [file a Rust
issue](https://github.com/rust-lang/rust/issues).

## Example

```rust,no_run
let x = 3.14;
let y = 1_f64 / x;
```

Use instead:

```rust,no_run
let x = std::f32::consts::PI;
let y = std::f64::consts::FRAC_1_PI;
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`approx_const.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/approx_const.rs#L11).
