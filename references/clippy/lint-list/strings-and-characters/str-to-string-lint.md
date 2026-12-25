# `clippy::str_to_string` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: using `to_string()` on a `&str`, which should be `to_owned()`

## What it does

This lint checks for `.to_string()` method calls on values of type `&str`.

## Why restrict this?

The `to_string` method is also used on other types to convert them to a string.
When called on a `&str` it turns the `&str` into the owned variant `String`, which can be
more specifically expressed with `.to_owned()`.

## Example

```rust,no_run
let _ = "str".to_string();
```

Use instead:

```rust,no_run
let _ = "str".to_owned();
```

Source: [`strings.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/strings.rs#L12).
