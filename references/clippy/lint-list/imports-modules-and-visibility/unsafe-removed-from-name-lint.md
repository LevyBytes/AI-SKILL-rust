# `clippy::unsafe_removed_from_name` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: `unsafe` removed from API names on import

## What it does

Checks for imports that remove "unsafe" from an item's
name.

## Why is this bad?

Renaming makes it less clear which traits and
structures are unsafe.

## Example

```rust,ignore
use std::cell::{UnsafeCell as TotallySafeCell};

extern crate crossbeam;
use crossbeam::{spawn_unsafe as spawn};
```

Source: [`unsafe_removed_from_name.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unsafe_removed_from_name.rs#L7).
