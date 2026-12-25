# `Formatter`: `debug_map`

```rust
pub fn debug_map<'b>(&'b mut self) -> DebugMap<'b, 'a>
```

`impl<'a> Formatter<'a>`. Stable since 1.2.0.

Creates a `DebugMap` builder designed to assist with creation of
`fmt::Debug` implementations for map-like structures.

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
    format!("{:?}",  Foo(vec![("A".to_string(), 10), ("B".to_string(), 11)])),
    r#"{"A": 10, "B": 11}"#
 );
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L2821).
