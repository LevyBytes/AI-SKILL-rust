# `clippy::manual_is_power_of_two` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.83.0.

Message: manually reimplementing `is_power_of_two`

## What it does

Checks for expressions like `x.count_ones() == 1` or `x & (x - 1) == 0`, with x and unsigned integer, which may be manual
reimplementations of `x.is_power_of_two()`.

## Why is this bad?

Manual reimplementations of `is_power_of_two` increase code complexity for little benefit.

## Example

```rust,no_run
let a: u32 = 4;
let result = a.count_ones() == 1;
```

Use instead:

```rust,no_run
let a: u32 = 4;
let result = a.is_power_of_two();
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_is_power_of_two.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_is_power_of_two.rs#L13).
