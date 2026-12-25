# Unstable library features: floating point and complex numbers

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `complex_numbers` | `Complex::add`, `Complex::default`, `Complex::Output` and 8 more | [#154023](https://github.com/rust-lang/rust/issues/154023) |
| `convert_float_to_int` | `convert::num::FloatToInt` | [#67057](https://github.com/rust-lang/rust/issues/67057) |
| `core_float_math` | `f64::math::floor`, `f32::math::fract`, `f64::math::cbrt` and 24 more | [#137578](https://github.com/rust-lang/rust/issues/137578) |
| `core_private_diy_float` | no public item | none |
| `dec2flt` | no public item | none |
| `f32_from_f16` | `f32::from` | [#154005](https://github.com/rust-lang/rust/issues/154005) |
| `float_bits_const` | `f128::BITS`, `f64::BITS`, `f32::BITS` and 1 more | [#151073](https://github.com/rust-lang/rust/issues/151073) |
| `float_conversions` | `f128::cast`, `f32::to_int_strict`, `f64::to_int_strict` and 14 more | [#159913](https://github.com/rust-lang/rust/issues/159913) |
| `float_erf` | `f64::erf`, `f32::erf`, `f64::erfc` and 1 more | [#136321](https://github.com/rust-lang/rust/issues/136321) |
| `float_exact_integer_constants` | `f16::MIN_EXACT_INTEGER`, `f128::MIN_EXACT_INTEGER`, `f32::MIN_EXACT_INTEGER` and 5 more | [#152466](https://github.com/rust-lang/rust/issues/152466) |
| `float_gamma` | `f64::ln_gamma`, `f32::ln_gamma`, `f64::gamma` and 1 more | [#99842](https://github.com/rust-lang/rust/issues/99842) |
| `float_masks` | `f64::MANTISSA_MASK`, `f64::SIGN_MASK`, `f16::MANTISSA_MASK` and 9 more | [#154064](https://github.com/rust-lang/rust/issues/154064) |
| `float_minimum_maximum` | `f32::minimum`, `f64::minimum`, `f32::maximum` and 1 more | [#91079](https://github.com/rust-lang/rust/issues/91079) |
| `float_nan_to` | `f64::nan_to`, `f16::nan_to`, `f32::nan_to` and 1 more | [#161248](https://github.com/rust-lang/rust/issues/161248) |
| `more_float_constants` | `f64::consts::SQRT_3`, `f128::consts::FRAC_1_SQRT_5`, `f32::consts::FRAC_1_SQRT_5` and 13 more | [#146939](https://github.com/rust-lang/rust/issues/146939) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
