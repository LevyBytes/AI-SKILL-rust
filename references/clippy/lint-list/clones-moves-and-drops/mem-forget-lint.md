# `clippy::mem_forget` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: `mem::forget` usage on `Drop` types, likely to cause memory leaks

## What it does

Checks for usage of `std::mem::forget(t)` where `t` is
`Drop` or has a field that implements `Drop`.

## Why restrict this?

`std::mem::forget(t)` prevents `t` from running its destructor, possibly causing leaks.
It is not possible to detect all means of creating leaks, but it may be desirable to
prohibit the simple ones.

## Example

```rust,no_run
# use std::mem;
# use std::rc::Rc;
mem::forget(Rc::new(55))
```

Source: [`drop_forget_ref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/drop_forget_ref.rs#L51).
