# `clippy::self_named_constructors` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.55.0.

Message: method should not have the same name as the type it is implemented for

## What it does

Warns when constructors have the same name as their types.

## Why is this bad?

Repeating the name of the type is redundant.

## Example

```rust,ignore
struct Foo {}

impl Foo {
    pub fn foo() -> Foo {
        Foo {}
    }
}
```

Use instead:

```rust,ignore
struct Foo {}

impl Foo {
    pub fn new() -> Foo {
        Foo {}
    }
}
```

Source: [`self_named_constructors.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/self_named_constructors.rs#L7).
