# `clippy::useless_concat` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.89.0.

Message: checks that the `concat` macro has at least two arguments

## What it does

Checks that the `concat!` macro has at least two arguments.

## Why is this bad?

If there are less than 2 arguments, then calling the macro is doing nothing.

## Example

```rust,no_run
let x = concat!("a");
```

Use instead:

```rust,no_run
let x = "a";
```

Source: [`useless_concat.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/useless_concat.rs#L11).
