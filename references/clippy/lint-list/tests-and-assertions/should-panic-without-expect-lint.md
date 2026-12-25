# `clippy::should_panic_without_expect` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.74.0.

Message: ensures that all `should_panic` attributes specify its expected panic message

## What it does

Checks for `#[should_panic]` attributes without specifying the expected panic message.

## Why is this bad?

The expected panic message should be specified to ensure that the test is actually
panicking with the expected message, and not another unrelated panic.

## Example

```rust,no_run
fn random() -> i32 { 0 }

#[should_panic]
#[test]
fn my_test() {
    let _ = 1 / random();
}
```

Use instead:

```rust,no_run
fn random() -> i32 { 0 }

#[should_panic = "attempt to divide by zero"]
#[test]
fn my_test() {
    let _ = 1 / random();
}
```

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L369).
