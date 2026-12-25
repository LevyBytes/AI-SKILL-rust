# `clippy::const_is_empty` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.79.0.

Message: is_empty() called on strings known at compile time

## What it does

It identifies calls to `.is_empty()` on constant values.

## Why is this bad?

String literals and constant values are known at compile time. Checking if they
are empty will always return the same value. This might not be the intention of
the expression.

## Example

```rust,no_run
let value = "";
if value.is_empty() {
    println!("the string is empty");
}
```

Use instead:

```rust,no_run
println!("the string is empty");
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L520).
