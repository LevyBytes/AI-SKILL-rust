# `clippy::suspicious_unary_op_formatting` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.40.0.

Message: suspicious formatting of unary `-` or `!` on the RHS of a BinOp

## What it does

Checks the formatting of a unary operator on the right hand side
of a binary operator. It lints if there is no space between the binary and unary operators,
but there is a space between the unary and its operand.

## Why is this bad?

This is either a typo in the binary operator or confusing.

## Example

```rust,no_run
# let foo = true;
# let bar = false;
// &&! looks like a different operator
if foo &&! bar {}
```

Use instead:

```rust,no_run
# let foo = true;
# let bar = false;
if foo && !bar {}
```

Source: [`formatting.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/formatting.rs#L110).
