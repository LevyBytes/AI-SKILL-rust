# `clippy::redundant_allocation` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.44.0.

Message: redundant allocation

## What it does

Checks for usage of redundant allocations anywhere in the code.

## Why is this bad?

Expressions such as `Rc<&T>`, `Rc<Rc<T>>`, `Rc<Arc<T>>`, `Rc<Box<T>>`, `Arc<&T>`, `Arc<Rc<T>>`,
`Arc<Arc<T>>`, `Arc<Box<T>>`, `Box<&T>`, `Box<Rc<T>>`, `Box<Arc<T>>`, `Box<Box<T>>`, add an unnecessary level of indirection.

## Example

```rust,no_run
# use std::rc::Rc;
fn foo(bar: Rc<&usize>) {}
```

Better:

```rust,no_run
fn foo(bar: &usize) {}
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)

Source: [`types/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/types/mod.rs#L266).
