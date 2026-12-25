# `clippy::needless_pass_by_value` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: functions taking arguments by value, but not consuming them in its body

## What it does

Checks for functions taking arguments by value, but not
consuming them in its
body.

## Why is this bad?

Taking arguments by reference is more flexible and can
sometimes avoid
unnecessary allocations.

## Known problems

* This lint suggests taking an argument by reference,
however sometimes it is better to let users decide the argument type
(by using `Borrow` trait, for example), depending on how the function is used.

## Example

```rust,no_run
fn foo(v: Vec<i32>) {
    assert_eq!(v.len(), 42);
}
```

should be

```rust,no_run
fn foo(v: &[i32]) {
    assert_eq!(v.len(), 42);
}
```

Source: [`needless_pass_by_value.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_pass_by_value.rs#L28).
