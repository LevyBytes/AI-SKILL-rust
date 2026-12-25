# `clippy::let_with_type_underscore` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.70.0.

Message: unneeded underscore type (`_`) in a variable declaration

## What it does

Detects when a variable is declared with an explicit type of `_`.

## Why is this bad?

It adds noise, `: _` provides zero clarity or utility.

## Example

```rust,ignore
let my_number: _ = 1;
```

Use instead:

```rust,ignore
let my_number = 1;
```

Source: [`let_with_type_underscore.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/let_with_type_underscore.rs#L8).
