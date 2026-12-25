# `clippy::too_many_arguments` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: functions with too many arguments

## What it does

Checks for functions with too many parameters.

## Why is this bad?

Functions with lots of parameters are considered bad
style and reduce readability (“what does the 5th parameter mean?”). Consider
grouping some parameters into a new type.

## Example

```rust,no_run
# struct Color;
fn foo(x: u32, y: u32, name: &str, c: Color, w: f32, h: f32, a: f32, b: f32) {
    // ..
}
```

## Configuration

- [`too-many-arguments-threshold`](../../configuration/lint-configuration/size-and-complexity-limits/function-type-and-trait-bound-limits.md#too-many-arguments-threshold): The maximum number of argument a function or method can have (default: `7`)

Source: [`functions/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/functions/mod.rs#L435).
