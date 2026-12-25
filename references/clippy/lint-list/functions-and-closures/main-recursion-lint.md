# `clippy::main_recursion` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.38.0.

Message: recursion using the entrypoint

## What it does

Checks for recursion using the entrypoint.

## Why is this bad?

Apart from special setups (which we could detect following attributes like #![no_std]),
recursing into main() seems like an unintuitive anti-pattern we should be able to detect.

## Example

```rust,no_run
fn main() {
    main();
}
```

Source: [`main_recursion.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/main_recursion.rs#L7).
