# `clippy::extra_unused_lifetimes` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: unused lifetimes in function definitions

## What it does

Checks for lifetimes in generics that are never used
anywhere else.

## Why is this bad?

The additional lifetimes make the code look more
complicated, while there is nothing out of the ordinary going on. Removing
them leads to more readable code.

## Example

```rust,no_run
// unnecessary lifetimes
fn unused_lifetime<'a>(x: u8) {
    // ..
}
```

Use instead:

```rust,no_run
fn no_lifetime(x: u8) {
    // ...
}
```

Source: [`lifetimes.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/lifetimes.rs#L62).
