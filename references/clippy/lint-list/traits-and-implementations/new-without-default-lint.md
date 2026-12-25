# `clippy::new_without_default` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: `pub fn new() -> Self` method without `Default` implementation

## What it does

Checks for public types with a `pub fn new() -> Self` method and no
implementation of
[`Default`](../../../core/default-trait/default-trait.md).

## Why is this bad?

The user might expect to be able to use
[`Default`](../../../core/default-trait/default-trait.md) as the
type can be constructed without arguments.

## Example

```rust,ignore
pub struct Foo(Bar);

impl Foo {
    pub fn new() -> Self {
        Foo(Bar::new())
    }
}
```

To fix the lint, add a `Default` implementation that delegates to `new`:

```rust,ignore
pub struct Foo(Bar);

impl Default for Foo {
    fn default() -> Self {
        Foo::new()
    }
}
```

## Past names

- `clippy::new_without_default_derive`

Source: [`new_without_default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/new_without_default.rs#L13).
