# `clippy::vec_box` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.33.0.

Message: usage of `Vec<Box<T>>` where T: Sized, vector elements are already on the heap

## What it does

Checks for usage of `Vec<Box<T>>` where T: Sized anywhere in the code.
Check the [Box documentation](../../../alloc/boxed/boxed-module.md) for more information.

## Why is this bad?

`Vec` already keeps its contents in a separate area on
the heap. So if you `Box` its contents, you just add another level of indirection.

## Example

```rust,no_run
struct X {
    values: Vec<Box<i32>>,
}
```

Better:

```rust,no_run
struct X {
    values: Vec<i32>,
}
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)
- [`vec-box-size-threshold`](../../configuration/lint-configuration/size-and-complexity-limits/stack-array-future-and-boxing-sizes.md#vec-box-size-threshold): The size of the boxed type in bytes, where boxing in a `Vec` is allowed (default: `4096`)

Source: [`types/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/types/mod.rs#L364).
