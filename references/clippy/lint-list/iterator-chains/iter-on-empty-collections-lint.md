# `clippy::iter_on_empty_collections` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.65.0.

Message: Iterator for empty array

## What it does

Checks for calls to `iter`, `iter_mut` or `into_iter` on empty collections

## Why is this bad?

It is simpler to use the empty function from the standard library:

## Example

```rust,no_run
use std::{slice, option};
let a: slice::Iter<i32> = [].iter();
let f: option::IntoIter<i32> = None.into_iter();
```

Use instead:

```rust,no_run
use std::iter;
let a: iter::Empty<i32> = iter::empty();
let b: iter::Empty<i32> = iter::empty();
```

## Known problems

The type of the resulting iterator might become incompatible with its usage

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1470).
