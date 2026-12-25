# `clippy::unnecessary_semicolon` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.86.0.

Message: unnecessary semicolon after expression returning `()`

## What it does

Checks for the presence of a semicolon at the end of
a `match` or `if` statement evaluating to `()`.

## Why is this bad?

The semicolon is not needed, and may be removed to
avoid confusion and visual clutter.

## Example

```rust,no_run
# let a: u32 = 42;
if a > 10 {
    println!("a is greater than 10");
};
```

Use instead:

```rust,no_run
# let a: u32 = 42;
if a > 10 {
    println!("a is greater than 10");
}
```

Source: [`unnecessary_semicolon.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unnecessary_semicolon.rs#L8).
