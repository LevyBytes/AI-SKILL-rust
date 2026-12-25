# `clippy::decimal_bitwise_operands` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.94.0.

Message: use binary, hex, or octal literals for bitwise operations

## What it does

Checks for decimal literals used as bit masks in bitwise operations.

## Why is this bad?

Using decimal literals for bit masks can make the code less readable and obscure the intended bit pattern.
Binary, hexadecimal, or octal literals make the bit pattern more explicit and easier to understand at a glance.

## Example

```rust,no_run
let a = 14 & 6; // Bit pattern is not immediately clear
```

Use instead:

```rust,no_run
let a = 0b1110 & 0b0110;
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L208).
