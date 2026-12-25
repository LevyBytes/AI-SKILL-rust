# `clippy::manual_ok_or` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.49.0.

Message: finds patterns that can be encoded more concisely with `Option::ok_or`

## What it does

Finds patterns that reimplement `Option::ok_or`.

## Why is this bad?

Concise code helps focusing on behavior instead of boilerplate.

## Examples

```rust,no_run
let foo: Option<i32> = None;
foo.map_or(Err("error"), |v| Ok(v));
```

Use instead:

```rust,no_run
let foo: Option<i32> = None;
foo.ok_or("error");
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1992).
