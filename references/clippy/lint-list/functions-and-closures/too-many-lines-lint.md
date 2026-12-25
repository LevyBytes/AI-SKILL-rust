# `clippy::too_many_lines` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.34.0.

Message: functions with too many lines

## What it does

Checks for functions with a large amount of lines.

## Why is this bad?

Functions with a lot of lines are harder to understand
due to having to look at a larger amount of code to understand what the
function is doing. Consider splitting the body of the function into
multiple functions.

## Example

```rust,no_run
fn im_too_long() {
    println!("");
    // ... 100 more LoC
    println!("");
}
```

## Configuration

- [`too-many-lines-threshold`](../../configuration/lint-configuration/size-and-complexity-limits/function-type-and-trait-bound-limits.md#too-many-lines-threshold): The maximum number of lines a function or method can have (default: `100`)

Source: [`functions/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/functions/mod.rs#L457).
