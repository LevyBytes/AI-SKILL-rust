# `Formatter`: `debug_list`

```rust
pub fn debug_list<'b>(&'b mut self) -> DebugList<'b, 'a>
```

`impl<'a> Formatter<'a>`. Stable since 1.2.0.

Creates a `DebugList` builder designed to assist with creation of
`fmt::Debug` implementations for list-like structures.

## Examples

```rust
use std::fmt;

struct Foo(Vec<i32>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_list().entries(self.0.iter()).finish()
    }
}

assert_eq!(format!("{:?}", Foo(vec![10, 11])), "[10, 11]");
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L2737).
