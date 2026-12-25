# `clippy::multiple_inherent_impl` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: Multiple inherent impl that could be grouped

## What it does

Checks for multiple inherent implementations of a struct

The config option controls the scope in which multiple inherent `impl` blocks for the same
struct are linted, allowing values of `module` (only within the same module), `file`
(within the same file), or `crate` (anywhere in the crate, default).

## Why restrict this?

Splitting the implementation of a type makes the code harder to navigate.

## Example

```rust,no_run
struct X;
impl X {
    fn one() {}
}
impl X {
    fn other() {}
}
```

Could be written:

```rust,no_run
struct X;
impl X {
    fn one() {}
    fn other() {}
}
```

## Configuration

- [`inherent-impl-lint-scope`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#inherent-impl-lint-scope): Sets the scope ("crate", "file", or "module") in which duplicate inherent `impl` blocks for the same type are linted. (default: `"crate"`)

Source: [`inherent_impl.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/inherent_impl.rs#L12).
