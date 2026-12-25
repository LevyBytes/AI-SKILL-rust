# `clippy::unit_arg` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: passing unit to a function

## What it does

Checks for passing a unit value as an argument to a function without using a
unit literal (`()`).

## Why is this bad?

This is likely the result of an accidental semicolon.

## Example

```rust,ignore
foo({
    let a = bar();
    baz(a);
})
```

Source: [`unit_types/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unit_types/mod.rs#L30).
