# `clippy::panic_in_result_fn` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.48.0.

Message: functions of type `Result<..>` that contain `panic!()` or assertion

## What it does

Checks for usage of `panic!` or assertions in a function whose return type is `Result`.

## Why restrict this?

For some codebases, it is desirable for functions of type result to return an error instead of crashing. Hence panicking macros should be avoided.

## Known problems

Functions called from a function returning a `Result` may invoke a panicking macro. This is not checked.

## Example

```rust,no_run
fn result_with_panic() -> Result<bool, String>
{
    panic!("error");
}
```

Use instead:

```rust,no_run
fn result_without_panic() -> Result<bool, String> {
    Err(String::from("error"))
}
```

Source: [`panic_in_result_fn.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/panic_in_result_fn.rs#L13).
