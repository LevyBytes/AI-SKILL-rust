# `clippy::large_const_arrays` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.44.0.

Message: large non-scalar const array may cause performance overhead

## What it does

Checks for large `const` arrays that should
be defined as `static` instead.

## Why is this bad?

Performance: const variables are inlined upon use.
Static items result in only one instance and has a fixed location in memory.

## Example

```rust,ignore
pub const a = [0u32; 1_000_000];
```

Use instead:

```rust,ignore
pub static a = [0u32; 1_000_000];
```

## Configuration

- [`array-size-threshold`](../../configuration/lint-configuration/size-and-complexity-limits/stack-array-future-and-boxing-sizes.md#array-size-threshold): The maximum allowed size for arrays on the stack (default: `16384`)

Source: [`large_const_arrays.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/large_const_arrays.rs#L11).
