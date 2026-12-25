# `clippy::box_collection` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.57.0.

Message: usage of `Box<Vec<T>>`, vector elements are already on the heap

## What it does

Checks for usage of `Box<T>` where T is a collection such as Vec anywhere in the code.
Check the [Box documentation](../../../alloc/boxed/boxed-module.md) for more information.

## Why is this bad?

Collections already keeps their contents in a separate area on
the heap. So if you `Box` them, you just add another level of indirection
without any benefit whatsoever.

## Example

```rust,ignore
struct X {
    values: Box<Vec<Foo>>,
}
```

Better:

```rust,ignore
struct X {
    values: Vec<Foo>,
}
```

## Past names

- `clippy::box_vec`

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)

Source: [`types/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/types/mod.rs#L50).
