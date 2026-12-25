# `clippy::large_stack_arrays` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.41.0.

Message: allocating large arrays on stack may cause stack overflow

## What it does

Checks for local arrays that may be too large.

## Why is this bad?

Large local arrays may cause stack overflow.

## Example

```rust,ignore
let a = [0u32; 1_000_000];
```

## Configuration

- [`array-size-threshold`](../../configuration/lint-configuration/size-and-complexity-limits/stack-array-future-and-boxing-sizes.md#array-size-threshold): The maximum allowed size for arrays on the stack (default: `16384`)

Source: [`large_stack_arrays.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/large_stack_arrays.rs#L15).
