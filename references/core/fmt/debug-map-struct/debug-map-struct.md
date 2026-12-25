# `std::fmt::DebugMap` struct

`std::fmt::DebugMap`, also `core::fmt::DebugMap`.

```rust
#[must_use = "must eventually call `finish()` on Debug builders"]
pub struct DebugMap<'a, 'b: 'a> { /* private fields */ }
```

Stable since 1.2.0.

A struct to help with [`fmt::Debug`](../debug-trait/debug-trait.md) implementations.

This is useful when you wish to output a formatted map as a part of your
[`Debug::fmt`](../debug-trait/fmt.md) implementation.

This can be constructed by the [`Formatter::debug_map`](../formatter-struct/debug-map.md) method.

## Examples

```rust
use std::fmt;

struct Foo(Vec<(String, i32)>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_map().entries(self.0.iter().map(|&(ref k, ref v)| (k, v))).finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![("A".to_string(), 10), ("B".to_string(), 11)])),
    r#"{"A": 10, "B": 11}"#,
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L1028).
