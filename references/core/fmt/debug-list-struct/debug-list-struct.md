# `std::fmt::DebugList` struct

`std::fmt::DebugList`, also `core::fmt::DebugList`.

```rust
#[must_use = "must eventually call `finish()` on Debug builders"]
pub struct DebugList<'a, 'b: 'a> { /* private fields */ }
```

Stable since 1.2.0.

A struct to help with [`fmt::Debug`](../debug-trait/debug-trait.md) implementations.

This is useful when you wish to output a formatted list of items as a part
of your [`Debug::fmt`](../debug-trait/fmt.md) implementation.

This can be constructed by the [`Formatter::debug_list`](../formatter-struct/debug-list.md) method.

## Examples

```rust
use std::fmt;

struct Foo(Vec<i32>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_list().entries(self.0.iter()).finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![10, 11])),
    "[10, 11]",
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L812).
