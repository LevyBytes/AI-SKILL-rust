# `clippy::suspicious_xor_used_as_pow` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.67.0.

Message: XOR (`^`) operator possibly used as exponentiation operator

## What it does

Warns for a Bitwise XOR (`^`) operator being probably confused as a powering. It will not trigger if any of the numbers are not in decimal.

## Why restrict this?

It's most probably a typo and may lead to unexpected behaviours.

## Example

```rust,no_run
let x = 3_i32 ^ 4_i32;
```

Use instead:

```rust,no_run
let x = 3_i32.pow(4);
```

Source: [`suspicious_xor_used_as_pow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/suspicious_xor_used_as_pow.rs#L9).
