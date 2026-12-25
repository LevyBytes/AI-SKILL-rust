# `clippy::transmute_int_to_bool` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: transmutes from an integer to a `bool`

## What it does

Checks for transmutes from an integer to a `bool`.

## Why is this bad?

This might result in an invalid in-memory representation of a `bool`.

## Example

```rust,no_run
let x = 1_u8;
unsafe {
    let _: bool = std::mem::transmute(x); // where x: u8
}

// should be:
let _: bool = x != 0;
```

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L189).
