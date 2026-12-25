# `clippy::implicit_saturating_add` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.66.0.

Message: Perform saturating addition instead of implicitly checking max bound of data type

## What it does

Checks for implicit saturating addition.

## Why is this bad?

The built-in function is more readable and may be faster.

## Example

```rust,no_run
let mut u:u32 = 7000;

if u != u32::MAX {
    u += 1;
}
```

Use instead:

```rust,no_run
let mut u:u32 = 7000;

u = u.saturating_add(1);
```

Source: [`implicit_saturating_add.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/implicit_saturating_add.rs#L12).
