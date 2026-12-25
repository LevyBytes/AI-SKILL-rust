# `clippy::new_ret_no_self` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: not returning type containing `Self` in a `new` method

## What it does

Checks for `new` not returning a type that contains `Self`.

## Why is this bad?

As a convention, `new` methods are used to make a new
instance of a type.

## Example

In an impl block:

```rust,no_run
# struct Foo;
# struct NotAFoo;
impl Foo {
    fn new() -> NotAFoo {
# NotAFoo
    }
}
```

```rust,no_run
# struct Foo;
struct Bar(Foo);
impl Foo {
    // Bad. The type name must contain `Self`
    fn new() -> Bar {
# Bar(Foo)
    }
}
```

```rust,no_run
# struct Foo;
# struct FooError;
impl Foo {
    // Good. Return type contains `Self`
    fn new() -> Result<Foo, FooError> {
# Ok(Foo)
    }
}
```

Or in a trait definition:

```rust,no_run
pub trait Trait {
    // Bad. The type name must contain `Self`
    fn new();
}
```

```rust,no_run
pub trait Trait {
    // Good. Return type contains `Self`
    fn new() -> Self;
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2727).
