# `Display`: `fmt`

```rust
fn fmt(&self, f: &mut Formatter<'_>) -> Result
```

Required. Stable since 1.0.0.

Formats the value using the given formatter.

## Errors

This function should return [`Err`](../result/result-enum/result-enum.md) if, and only if, the provided [`Formatter`](formatter-struct/formatter-struct.md) returns [`Err`](../result/result-enum/result-enum.md).
String formatting is considered an infallible operation; this function only
returns a [`Result`](result-alias.md) because writing to the underlying stream might fail and it must
provide a way to propagate the fact that an error has occurred back up the stack.

## Examples

```rust
use std::fmt;

struct Position {
    longitude: f32,
    latitude: f32,
}

impl fmt::Display for Position {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "({}, {})", self.longitude, self.latitude)
    }
}

assert_eq!(
    "(1.987, 2.983)",
    format!("{}", Position { longitude: 1.987, latitude: 2.983, }),
);
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L1212).
