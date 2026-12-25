# `clippy::string_add_assign` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: using `x = x + ..` where x is a `String` instead of `push_str()`

## What it does

Checks for string appends of the form `x = x + y` (without
`let`!).

## Why is this bad?

It's not really bad, but some people think that the
`.push_str(_)` method is more readable.

## Example

```rust,no_run
let mut x = "Hello".to_owned();
x = x + ", World";

// More readable
x += ", World";
x.push_str(", World");
```

Source: [`strings.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/strings.rs#L69).
