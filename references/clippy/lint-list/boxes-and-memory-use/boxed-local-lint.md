# `clippy::boxed_local` (perf)

Group: `clippy::perf`. Default level: warn. Added in: pre 1.29.0.

Message: using `Box<T>` where unnecessary

## What it does

Checks for usage of `Box<T>` where an unboxed `T` would
work fine.

## Why is this bad?

This is an unnecessary allocation, and bad for
performance. It is only necessary to allocate if you wish to move the box
into something.

## Example

```rust,no_run
fn foo(x: Box<u32>) {}
```

Use instead:

```rust,no_run
fn foo(x: u32) {}
```

## Configuration

- [`too-large-for-stack`](../../configuration/lint-configuration/size-and-complexity-limits/stack-array-future-and-boxing-sizes.md#too-large-for-stack): The maximum size of objects (in bytes) that will be linted. Larger objects are ok on the heap (default: `200`)

Source: [`escape.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/escape.rs#L27).
