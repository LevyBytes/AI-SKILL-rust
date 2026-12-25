# `clippy::needless_else` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.72.0.

Message: empty else branch

## What it does

Checks for empty `else` branches.

## Why is this bad?

An empty else branch does nothing and can be removed.

## Example

```rust,no_run
# fn check() -> bool { true }
if check() {
    println!("Check successful!");
} else {
}
```

Use instead:

```rust,no_run
# fn check() -> bool { true }
if check() {
    println!("Check successful!");
}
```

Source: [`needless_else.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_else.rs#L7).
