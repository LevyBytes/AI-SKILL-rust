# `clippy::imprecise_flops` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.43.0.

Message: usage of imprecise floating point operations

## What it does

Looks for floating-point expressions that
can be expressed using built-in methods to improve accuracy
at the cost of performance.

## Why is this bad?

Negatively impacts accuracy.

## Example

```rust,no_run
let a = 3f32;
let _ = a.powf(1.0 / 3.0);
let _ = (1.0 + a).ln();
let _ = a.exp() - 1.0;
```

Use instead:

```rust,no_run
let a = 3f32;
let _ = a.cbrt();
let _ = a.ln_1p();
let _ = a.exp_m1();
```

Source: [`floating_point_arithmetic/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/floating_point_arithmetic/mod.rs#L20).
