# `clippy::is_digit_ascii_radix` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.62.0.

Message: use of `char::is_digit(..)` with literal radix of 10 or 16

## What it does

Finds usages of [`char::is_digit`](../../../core/primitive-types/char-type/integers-and-digits/is-digit.md) that
can be replaced with [`is_ascii_digit`](../../../core/primitive-types/char-type/ascii/is-ascii-digit.md) or
[`is_ascii_hexdigit`](../../../core/primitive-types/char-type/ascii/is-ascii-octdigit-and-is-ascii-hexdigit.md#is_ascii_hexdigit).

## Why is this bad?

`is_digit(..)` is slower and requires specifying the radix.

## Example

```rust,no_run
let c: char = '6';
c.is_digit(10);
c.is_digit(16);
```

Use instead:

```rust,no_run
let c: char = '6';
c.is_ascii_digit();
c.is_ascii_hexdigit();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1224).
