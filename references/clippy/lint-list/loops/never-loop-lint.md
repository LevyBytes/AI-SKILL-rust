# `clippy::never_loop` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: any loop that will always `break` or `return`

## What it does

Checks for loops that will always `break`, `return` or
`continue` an outer loop.

## Why is this bad?

This loop never loops, all it does is obfuscating the
code.

## Example

```rust,no_run
loop {
    ..;
    break;
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L584).
