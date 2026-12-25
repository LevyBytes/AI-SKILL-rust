# `clippy::excessive_precision` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: excessive precision for float literal

## What it does

Checks for float literals with a precision greater
than that supported by the underlying type.

The lint is suppressed for literals with over `const_literal_digits_threshold` digits.

## Why is this bad?

Rust will truncate the literal silently.

## Example

```rust,no_run
let v: f32 = 0.123_456_789_9;
println!("{}", v); //  0.123_456_789
```

Use instead:

```rust,no_run
let v: f64 = 0.123_456_789_9;
println!("{}", v); //  0.123_456_789_9
```

## Configuration

- [`const-literal-digits-threshold`](../../configuration/lint-configuration/code-style/numeric-literal-and-bit-mask-options.md#const-literal-digits-threshold): The minimum digits a const float literal must have to supress the `excessive_precicion` lint (default: `30`)

Source: [`float_literal.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/float_literal.rs#L11).
