# `clippy::nonnull_unchecked_on_box_ptr` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.98.0.

Message: checks for uses of `NonNull::new_unchecked` with `Box::into_raw`

## What it does

Checks for uses of `NonNull::new_unchecked(Box::into_raw(x))`.

## Why is this bad?

`NonNull::new_unchecked` is an unsafe function with a safe alternative when coming
from a `Box`.

## Example

```rust,no_run
use std::ptr::NonNull;
let one = Box::new(1);
let ptr = unsafe { NonNull::new_unchecked(Box::into_raw(one)) };
```

Use instead:

```rust,no_run
use std::ptr::NonNull;
let one = Box::new(1);
let ptr = Box::into_non_null(one);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`nonnull_unchecked_on_box_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/nonnull_unchecked_on_box_ptr.rs#L13).
