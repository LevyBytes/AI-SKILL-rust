# `clippy::cmp_null` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: comparing a pointer to a null pointer, suggesting to use `.is_null()` instead

## What it does

This lint checks for equality comparisons with `ptr::null` or `ptr::null_mut`

## Why is this bad?

It's easier and more readable to use the inherent
`.is_null()`
method instead

## Example

```rust,ignore
use std::ptr;

if x == ptr::null() {
    // ..
}
```

Use instead:

```rust,ignore
if x.is_null() {
    // ..
}
```

Source: [`ptr/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ptr/mod.rs#L9).
