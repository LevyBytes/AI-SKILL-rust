# `clippy::verbose_bit_mask` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: expressions where a bit mask is less readable than the corresponding method call

## What it does

Checks for bit masks that can be replaced by a call
to `trailing_zeros`

## Why is this bad?

`x.trailing_zeros() >= 4` is much clearer than `x & 15 == 0`

## Example

```rust,no_run
# let x = 1;
if x & 0b1111 == 0 { }
```

Use instead:

```rust,no_run
# let x: i32 = 1;
if x.trailing_zeros() >= 4 { }
```

## Configuration

- [`verbose-bit-mask-threshold`](../../configuration/lint-configuration/code-style/numeric-literal-and-bit-mask-options.md#verbose-bit-mask-threshold): The maximum allowed size of a bit mask before suggesting to use 'trailing_zeros' (default: `1`)

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L967).
