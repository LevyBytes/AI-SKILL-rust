# `clippy::default_numeric_fallback` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.52.0.

Message: usage of unconstrained numeric literals which may cause default numeric fallback.

## What it does

Checks for usage of unconstrained numeric literals which may cause default numeric fallback in type
inference.

Default numeric fallback means that if numeric types have not yet been bound to concrete
types at the end of type inference, then integer type is bound to `i32`, and similarly
floating type is bound to `f64`.

See [RFC0212](https://github.com/rust-lang/rfcs/blob/master/text/0212-restore-int-fallback.md) for more information about the fallback.

## Why restrict this?

To ensure that every numeric type is chosen explicitly rather than implicitly.

## Known problems

This lint is implemented using a custom algorithm independent of rustc's inference,
which results in many false positives and false negatives.

## Example

```rust,no_run
let i = 10;
let f = 1.23;
```

Use instead:

```rust,no_run
let i = 10_i32;
let f = 1.23_f64;
```

Source: [`default_numeric_fallback.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/default_numeric_fallback.rs#L15).
