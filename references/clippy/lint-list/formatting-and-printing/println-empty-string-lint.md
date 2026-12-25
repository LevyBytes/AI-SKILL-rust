# `clippy::println_empty_string` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `println!("")` with an empty string

## What it does

This lint warns when you use `println!("")` to
print a newline.

## Why is this bad?

You should use `println!()`, which is simpler.

## Example

```rust,no_run
println!("");
```

Use instead:

```rust,no_run
println!();
```

Source: [`write/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/write/mod.rs#L105).
