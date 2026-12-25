# `DebugStruct`: `finish` and `finish_non_exhaustive`

## `finish_non_exhaustive`

```rust
pub fn finish_non_exhaustive(&mut self) -> Result
```

`impl<'a, 'b: 'a> DebugStruct<'a, 'b>`. Stable since 1.53.0.

Marks the struct as non-exhaustive, indicating to the reader that there are some other
fields that are not shown in the debug representation.

### Examples

```rust
use std::fmt;

struct Bar {
    bar: i32,
    hidden: f32,
}

impl fmt::Debug for Bar {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_struct("Bar")
           .field("bar", &self.bar)
           .finish_non_exhaustive() // Show that some other field(s) exist.
    }
}

assert_eq!(
    format!("{:?}", Bar { bar: 10, hidden: 1.0 }),
    "Bar { bar: 10, .. }",
);
```

## `finish`

```rust
pub fn finish(&mut self) -> Result
```

`impl<'a, 'b: 'a> DebugStruct<'a, 'b>`. Stable since 1.2.0.

Finishes output and returns any error encountered.

### Examples

```rust
use std::fmt;

struct Bar {
    bar: i32,
    baz: String,
}

impl fmt::Debug for Bar {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_struct("Bar")
           .field("bar", &self.bar)
           .field("baz", &self.baz)
           .finish() // You need to call it to "finish" the
                     // struct formatting.
    }
}

assert_eq!(
    format!("{:?}", Bar { bar: 10, baz: "Hello World".to_string() }),
    r#"Bar { bar: 10, baz: "Hello World" }"#,
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L249).
