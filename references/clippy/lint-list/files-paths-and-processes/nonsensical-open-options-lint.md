# `clippy::nonsensical_open_options` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: nonsensical combination of options for opening a file

## What it does

Checks for duplicate open options as well as combinations
that make no sense.

## Why is this bad?

In the best case, the code will be harder to read than
necessary. I don't know the worst case.

## Example

```rust,no_run
use std::fs::OpenOptions;

OpenOptions::new().read(true).truncate(true);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2807).
