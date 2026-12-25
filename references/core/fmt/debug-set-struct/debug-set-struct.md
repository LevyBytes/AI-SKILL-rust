# `std::fmt::DebugSet` struct

`std::fmt::DebugSet`, also `core::fmt::DebugSet`.

```rust
#[must_use = "must eventually call `finish()` on Debug builders"]
pub struct DebugSet<'a, 'b: 'a> { /* private fields */ }
```

Stable since 1.2.0.

A struct to help with [`fmt::Debug`](../debug-trait/debug-trait.md) implementations.

This is useful when you wish to output a formatted set of items as a part
of your [`Debug::fmt`](../debug-trait/fmt.md) implementation.

This can be constructed by the [`Formatter::debug_set`](../formatter-struct/debug-set.md) method.

## Examples

```rust
use std::fmt;

struct Foo(Vec<i32>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_set().entries(self.0.iter()).finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![10, 11])),
    "{10, 11}",
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L595).
