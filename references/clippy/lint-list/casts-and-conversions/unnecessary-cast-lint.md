# `clippy::unnecessary_cast` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: cast to the same type, e.g., `x as i32` where `x: i32`

## What it does

Checks for casts to the same type, casts of int literals to integer
types, casts of float literals to float types, and casts between raw
pointers that don't change type or constness.

## Why is this bad?

It's just unnecessary.

## Known problems

When the expression on the left is a function call, the lint considers
the return type to be a type alias if it's aliased through a `use`
statement (like `use std::io::Result as IoResult`). It will not lint
such cases.

This check will only work on primitive types without any intermediate
references: raw pointers and trait objects may or may not work.

## Example

```rust,no_run
let _ = 2i32 as i32;
let _ = 0.5 as f32;
```

Better:

```rust,no_run
let _ = 2_i32;
let _ = 0.5_f32;
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L789).
