# `clippy::while_let_loop` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: `loop { if let { ... } else break }`, which can be written as a `while let` loop

## What it does

Detects `loop + match` combinations that are easier
written as a `while let` loop.

## Why is this bad?

The `while let` loop is usually shorter and more
readable.

## Example

```rust,no_run
let y = Some(1);
loop {
    let x = match y {
        Some(x) => x,
        None => break,
    };
    // ..
}
```

Use instead:

```rust,no_run
let y = Some(1);
while let Some(x) = y {
    // ..
};
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L757).
