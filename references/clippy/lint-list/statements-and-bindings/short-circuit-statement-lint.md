# `clippy::short_circuit_statement` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: using a short circuit boolean condition as a statement

## What it does

Checks for the use of short circuit boolean conditions as
a
statement.

## Why is this bad?

Using a short circuit boolean condition as a statement
may hide the fact that the second part is executed or not depending on the
outcome of the first part.

## Example

```rust,ignore
f() && g(); // We should write `if f() { g(); }`.
```

Source: [`misc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/misc.rs#L12).
