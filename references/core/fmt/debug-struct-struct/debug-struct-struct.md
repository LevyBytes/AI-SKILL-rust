# `std::fmt::DebugStruct` struct

`std::fmt::DebugStruct`, also `core::fmt::DebugStruct`.

```rust
#[must_use = "must eventually call `finish()` on Debug builders"]
pub struct DebugStruct<'a, 'b: 'a> { /* private fields */ }
```

Stable since 1.2.0.

A struct to help with [`fmt::Debug`](../debug-trait/debug-trait.md) implementations.

This is useful when you wish to output a formatted struct as a part of your
[`Debug::fmt`](../debug-trait/fmt.md) implementation.

This can be constructed by the [`Formatter::debug_struct`](../formatter-struct/debug-struct.md) method.

## Examples

```rust
use std::fmt;

struct Foo {
    bar: i32,
    baz: String,
}

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_struct("Foo")
           .field("bar", &self.bar)
           .field("baz", &self.baz)
           .finish()
    }
}

assert_eq!(
    format!("{:?}", Foo { bar: 10, baz: "Hello World".to_string() }),
    r#"Foo { bar: 10, baz: "Hello World" }"#,
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L112).
