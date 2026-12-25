# Limits: the `recursion_limit` attribute

## Limits

r[attributes.limits]

r[attributes.limits.intro]
The following [attributes](attributes.md) affect compile-time limits.

## The `recursion_limit` attribute

r[attributes.limits.recursion_limit]

r[attributes.limits.recursion_limit.intro]
The *`recursion_limit` attribute* may be applied at the [crate](../crates-and-source-files.md) level to set the
maximum depth for potentially infinitely-recursive compile-time operations
like macro expansion or auto-dereference.

r[attributes.limits.recursion_limit.syntax]
It uses the [MetaNameValueStr](meta-item-attribute-syntax.md)
syntax to specify the recursion depth.

> [!NOTE]
> The default in `rustc` is 128.

```rust,compile_fail
#![recursion_limit = "4"]

macro_rules! a {
    () => { a!(1); };
    (1) => { a!(2); };
    (2) => { a!(3); };
    (3) => { a!(4); };
    (4) => { };
}

// This fails to expand because it requires a recursion depth greater than 4.
a!{}
```

```rust,compile_fail
#![recursion_limit = "1"]

// This fails because it requires two recursive steps to auto-dereference.
(|_: &u8| {})(&&&1);
```

Source: [`limits`](https://doc.rust-lang.org/1.100.1/reference/attributes/limits.html).
