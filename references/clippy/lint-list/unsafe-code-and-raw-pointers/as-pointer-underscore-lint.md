# `clippy::as_pointer_underscore` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.85.0.

Message: detects `as *mut _` and `as *const _` conversion

## What it does

Checks for the usage of `as *const _` or `as *mut _` conversion using inferred type.

## Why restrict this?

The conversion might include a dangerous cast that might go undetected due to the type being inferred.

## Example

```rust,no_run
fn as_usize<T>(t: &T) -> usize {
    // BUG: `t` is already a reference, so we will here
    // return a dangling pointer to a temporary value instead
    &t as *const _ as usize
}
```

Use instead:

```rust,no_run
fn as_usize<T>(t: &T) -> usize {
    t as *const T as usize
}
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L36).
