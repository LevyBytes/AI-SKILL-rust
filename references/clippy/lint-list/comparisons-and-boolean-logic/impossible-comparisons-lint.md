# `clippy::impossible_comparisons` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.73.0.

Message: double comparisons that will never evaluate to `true`

## What it does

Checks for double comparisons that can never succeed

## Why is this bad?

The whole expression can be replaced by `false`,
which is probably not the programmer's intention

## Example

```rust,no_run
# let status_code = 200;
if status_code <= 400 && status_code > 500 {}
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L539).
