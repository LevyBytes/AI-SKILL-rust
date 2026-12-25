# `clippy::size_of_in_element_count` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.50.0.

Message: using `size_of::<T>` or `size_of_val::<T>` where a count of elements of `T` is expected

## What it does

Detects expressions where
`size_of::<T>` or `size_of_val::<T>` is used as a
count of elements of type `T`

## Why is this bad?

These functions expect a count
of `T` and not a number of bytes

## Example

```rust,no_run
# use std::ptr::copy_nonoverlapping;
const SIZE: usize = 128;
let x = [2u8; SIZE];
let mut y = [2u8; SIZE];
unsafe { copy_nonoverlapping(x.as_ptr(), y.as_mut_ptr(), size_of::<u8>() * SIZE) };
```

Source: [`size_of_in_element_count.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/size_of_in_element_count.rs#L8).
