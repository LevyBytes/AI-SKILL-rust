# `clippy::assertions_on_result_states` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.64.0.

Message: `assert!(r.is_ok())` or `assert!(r.is_err())` gives worse panic messages than directly calling `r.unwrap()` or `r.unwrap_err()`

## What it does

Checks for `assert!(r.is_ok())` or `assert!(r.is_err())` calls.

## Why restrict this?

This form of assertion does not show any of the information present in the `Result`
other than which variant it isn’t.

## Known problems

The suggested replacement decreases the readability of code and log output.

## Example

```rust,no_run
# let r = Ok::<_, ()>(());
assert!(r.is_ok());
# let r = Err::<(), _>(());
assert!(r.is_err());
```

Use instead:

```rust,no_run
# let r = Ok::<_, ()>(());
r.unwrap();
# let r = Err::<(), _>(());
r.unwrap_err();
```

Source: [`assertions_on_result_states.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/assertions_on_result_states.rs#L14).
