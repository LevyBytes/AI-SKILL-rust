# `clippy::unnecessary_owned_empty_strings` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.62.0.

Message: detects cases of references to owned empty strings being passed as an argument to a function expecting `&str`

## What it does

Detects cases of owned empty strings being passed as an argument to a function expecting `&str`

## Why is this bad?

This results in longer and less readable code

## Example

```rust,no_run
vec!["1", "2", "3"].join(&String::new());
```

Use instead:

```rust,no_run
vec!["1", "2", "3"].join("");
```

Source: [`unnecessary_owned_empty_strings.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unnecessary_owned_empty_strings.rs#L11).
