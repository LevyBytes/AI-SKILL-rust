# `clippy::let_unit_value` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: creating a `let` binding to a value of unit type, which usually can't be used afterwards

## What it does

Checks for binding a unit value.

## Why is this bad?

A unit value cannot usefully be used anywhere. So
binding one is kind of pointless.

## Example

```rust,no_run
let x = {
    1;
};
```

Source: [`unit_types/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unit_types/mod.rs#L10).
