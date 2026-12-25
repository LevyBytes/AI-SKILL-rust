# `clippy::to_digit_is_some` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.41.0.

Message: `char.is_digit()` is clearer

## What it does

Checks for `.to_digit(..).is_some()` on `char`s.

## Why is this bad?

This is a convoluted way of checking if a `char` is a digit. It's
more straight forward to use the dedicated `is_digit` method.

## Example

```rust,no_run
# let c = 'c';
# let radix = 10;
let is_digit = c.to_digit(radix).is_some();
```

can be written as:

```rust,no_run
# let c = 'c';
# let radix = 10;
let is_digit = c.is_digit(radix);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`to_digit_is_some.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/to_digit_is_some.rs#L11).
