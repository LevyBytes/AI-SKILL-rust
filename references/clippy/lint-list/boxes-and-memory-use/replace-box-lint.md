# `clippy::replace_box` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.92.0.

Message: assigning a newly created box to `Box<T>` is inefficient

## What it does

Detects assignments of `Default::default()` or `Box::new(value)`
to a place of type `Box<T>`.

## Why is this bad?

This incurs an extra heap allocation compared to assigning the boxed
storage.

## Example

```rust,no_run
let mut b = Box::new(1u32);
b = Default::default();
```

Use instead:

```rust,no_run
let mut b = Box::new(1u32);
*b = Default::default();
```

Source: [`replace_box.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/replace_box.rs#L18).
