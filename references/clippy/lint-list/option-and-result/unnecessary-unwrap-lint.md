# `clippy::unnecessary_unwrap` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: checks for calls of `unwrap[_err]()` that cannot fail

## What it does

Checks for calls of `unwrap[_err]()` that cannot fail.

## Why is this bad?

Using `if let` or `match` is more idiomatic.

## Example

```rust,no_run
# let option = Some(0);
# fn do_something_with(_x: usize) {}
if option.is_some() {
    do_something_with(option.unwrap())
}
```

Could be written:

```rust,no_run
# let option = Some(0);
# fn do_something_with(_x: usize) {}
if let Some(value) = option {
    do_something_with(value)
}
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`unwrap.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unwrap.rs#L51).
