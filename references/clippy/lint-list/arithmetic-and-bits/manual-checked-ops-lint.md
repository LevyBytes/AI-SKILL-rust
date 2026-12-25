# `clippy::manual_checked_ops` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.95.0.

Message: manual zero checks before dividing integers

## What it does

Detects manual zero checks before dividing integers, such as `if x != 0 { y / x }`.

## Why is this bad?

`checked_div` already handles the zero case and makes the intent clearer while avoiding a
panic from a manual division.

## Example

```rust,no_run
# let (a, b) = (10u32, 5u32);
if b != 0 {
    let result = a / b;
    println!("{result}");
}
```

Use instead:

```rust,no_run
# let (a, b) = (10u32, 5u32);
if let Some(result) = a.checked_div(b) {
    println!("{result}");
}
```

Source: [`manual_checked_ops.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_checked_ops.rs#L10).
