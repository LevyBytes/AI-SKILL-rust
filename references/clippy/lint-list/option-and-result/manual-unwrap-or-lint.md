# `clippy::manual_unwrap_or` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.49.0.

Message: finds patterns that can be encoded more concisely with `Option::unwrap_or` or `Result::unwrap_or`

## What it does

Finds patterns that reimplement `Option::unwrap_or` or `Result::unwrap_or`.

## Why is this bad?

Concise code helps focusing on behavior instead of boilerplate.

## Example

```rust,no_run
let foo: Option<i32> = None;
match foo {
    Some(v) => v,
    None => 1,
};
```

Use instead:

```rust,no_run
let foo: Option<i32> = None;
foo.unwrap_or(1);
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L198).
