# `clippy::single_range_in_vec_init` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.72.0.

Message: checks for initialization of `Vec` or arrays which consist of a single range

## What it does

Checks for `Vec` or array initializations that contain only one range.

## Why is this bad?

This is almost always incorrect, as it will result in a `Vec` that has only one element.
Almost always, the programmer intended for it to include all elements in the range or for
the end of the range to be the length instead.

## Example

```rust,no_run
let x = [0..200];
```

Use instead:

```rust,no_run
// If it was intended to include every element in the range...
let x = (0..200).collect::<Vec<i32>>();
// ...Or if 200 was meant to be the len
let x = [0; 200];
```

Source: [`single_range_in_vec_init.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/single_range_in_vec_init.rs#L13).
