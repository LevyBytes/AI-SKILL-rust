# `clippy::borrowed_box` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: a borrow of a boxed type

## What it does

Checks for usage of `&Box<T>` anywhere in the code.
Check the [Box documentation](../../../alloc/boxed/boxed-module.md) for more information.

## Why is this bad?

A `&Box<T>` parameter requires the function caller to box `T` first before passing it to a function.
Using `&T` defines a concrete type for the parameter and generalizes the function, this would also
auto-deref to `&T` at the function call site if passed a `&Box<T>`.

## Example

```rust,ignore
fn foo(bar: &Box<T>) { ... }
```

Better:

```rust,ignore
fn foo(bar: &T) { ... }
```

Source: [`types/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/types/mod.rs#L24).
