# `std::fmt::DebugTuple` struct

`std::fmt::DebugTuple`, also `core::fmt::DebugTuple`.

```rust
#[must_use = "must eventually call `finish()` on Debug builders"]
pub struct DebugTuple<'a, 'b: 'a> { /* private fields */ }
```

Stable since 1.2.0.

A struct to help with [`fmt::Debug`](../debug-trait/debug-trait.md) implementations.

This is useful when you wish to output a formatted tuple as a part of your
[`Debug::fmt`](../debug-trait/fmt.md) implementation.

This can be constructed by the [`Formatter::debug_tuple`](../formatter-struct/debug-tuple.md) method.

## Examples

```rust
use std::fmt;

struct Foo(i32, String);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_tuple("Foo")
           .field(&self.0)
           .field(&self.1)
           .finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(10, "Hello World".to_string())),
    r#"Foo(10, "Hello World")"#,
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L341).
