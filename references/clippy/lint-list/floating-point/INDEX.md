# Floating-point values

- Open when Clippy reports `clippy::float_cmp`, which flags `==` and `!=` between floating-point values. [`clippy::float_cmp` (pedantic)](float-cmp-lint.md).
- Open when Clippy reports `clippy::float_cmp_const`, which flags `==` and `!=` with a constant floating-point value. [`clippy::float_cmp_const` (restriction)](float-cmp-const-lint.md).
- Open when Clippy reports `clippy::float_equality_without_abs`, which flags statements of the form `(a - b) < f32::EPSILON` or `(a - b) < f64::EPSILON`. [`clippy::float_equality_without_abs` (suspicious)](float-equality-without-abs-lint.md).
- Open when Clippy reports `clippy::neg_cmp_op_on_partial_ord`, which flags `!(a <= b)` on types with only a partial order, such as `f64`. [`clippy::neg_cmp_op_on_partial_ord` (complexity)](neg-cmp-op-on-partial-ord-lint.md).
- Open when Clippy reports `clippy::manual_is_finite`, which flags `x != f32::INFINITY && x != f32::NEG_INFINITY` and similar tests, where `is_finite` would do. [`clippy::manual_is_finite` (style)](manual-is-finite-lint.md).
- Open when Clippy reports `clippy::manual_is_infinite`, which flags `x == f32::INFINITY || x == f32::NEG_INFINITY`, where `is_infinite` would do. [`clippy::manual_is_infinite` (style)](manual-is-infinite-lint.md).
- Open when Clippy reports `clippy::zero_divided_by_zero`, which flags `0.0 / 0.0`, where `f32::NAN` or `f64::NAN` would do. [`clippy::zero_divided_by_zero` (complexity)](zero-divided-by-zero-lint.md).
- Open when Clippy reports `clippy::approx_constant`, which flags float literals close to a constant such as `PI` or `E` that `std::f32::consts` or `std::f64::consts` defines. [`clippy::approx_constant` (correctness)](approx-constant-lint.md).
- Open when Clippy reports `clippy::excessive_precision`, which flags float literals with a precision greater than that supported by the underlying type. [`clippy::excessive_precision` (style)](excessive-precision-lint.md).
- Open when Clippy reports `clippy::lossy_float_literal`, which flags whole float literals that the type cannot store exactly. [`clippy::lossy_float_literal` (restriction)](lossy-float-literal-lint.md).
- Open when Clippy reports `clippy::suboptimal_flops`, which flags float expressions that a built-in method would compute faster and more accurately. [`clippy::suboptimal_flops` (nursery)](suboptimal-flops-lint.md).
- Open when Clippy reports `clippy::imprecise_flops`, which flags float expressions that a built-in method would compute more accurately but more slowly. [`clippy::imprecise_flops` (nursery)](imprecise-flops-lint.md).
- Open when Clippy reports `clippy::unused_rounding`, which flags `floor`, `ceil` or `round` on a float literal that is already a whole number. [`clippy::unused_rounding` (nursery)](unused-rounding-lint.md).
- Open when Clippy reports `clippy::while_float`, which flags `while` loops that compare floating-point values. [`clippy::while_float` (nursery)](while-float-lint.md).
- Open when Clippy reports `clippy::float_arithmetic`, which flags every calculation with floats, for embedded or kernel code that must do without them. [`clippy::float_arithmetic` (restriction)](float-arithmetic-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
