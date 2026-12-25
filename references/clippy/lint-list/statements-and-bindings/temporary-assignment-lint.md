# `clippy::temporary_assignment` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: assignments to temporaries

## What it does

Checks for construction of a structure or tuple just to
assign a value in it.

## Why is this bad?

Readability. If the structure is only created to be
updated, why not write the structure you want in the first place?

## Example

```rust,no_run
(0, 0).0 = 1
```

Source: [`temporary_assignment.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/temporary_assignment.rs#L6).
