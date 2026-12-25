# `clippy::modulo_arithmetic` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.42.0.

Message: any modulo arithmetic statement

## What it does

Checks for modulo arithmetic.

## Why restrict this?

The results of modulo (`%`) operation might differ
depending on the language, when negative numbers are involved.
If you interop with different languages it might be beneficial
to double check all places that use modulo arithmetic.

For example, in Rust `17 % -3 = 2`, but in Python `17 % -3 = -1`.

## Example

```rust,no_run
let x = -17 % 3;
```

## Configuration

- [`allow-comparison-to-zero`](../../configuration/lint-configuration/arithmetic-and-comparison-to-zero-options.md#allow-comparison-to-zero): Don't lint when comparing the result of a modulo operation to zero. (default: `true`)

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L809).
