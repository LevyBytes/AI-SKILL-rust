# `clippy::unnecessary_literal_unwrap` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.72.0.

Message: using `unwrap()` related calls on `Result` and `Option` constructors

## What it does

Checks for `.unwrap()` related calls on `Result`s and `Option`s that are constructed.

## Why is this bad?

It is better to write the value directly without the indirection.

## Examples

```rust,no_run
let val1 = Some(1).unwrap();
let val2 = Ok::<_, ()>(1).unwrap();
let val3 = Err::<(), _>(1).unwrap_err();
```

Use instead:

```rust,no_run
let val1 = 1;
let val2 = 1;
let val3 = 1;
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4480).
