# `clippy::legacy_numeric_constants` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.79.0.

Message: checks for usage of legacy std numeric constants and methods

## What it does

Checks for usage of `<integer>::max_value()`, `std::<integer>::MAX`,
`std::<float>::EPSILON`, etc.

## Why is this bad?

All of these have been superseded by the associated constants on their respective types,
such as `i128::MAX`. These legacy items may be deprecated in a future version of rust.

## Example

```rust
let eps = std::f32::EPSILON;
```

Use instead:

```rust
let eps = f32::EPSILON;
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`legacy_numeric_constants.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/legacy_numeric_constants.rs#L13).
