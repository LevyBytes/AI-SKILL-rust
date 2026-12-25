# `std::num::ParseFloatError` struct

```rust
pub struct ParseFloatError { /* private fields */ }
```

`std::num::ParseFloatError`, also `core::num::ParseFloatError`. Stable since 1.0.0.

An error which can be returned when parsing a float.

This error is used as the error type for the [`FromStr`](../str/from-str-trait.md) implementation
for [`f32`](../primitive-types/float-types/f32-type.md) and [`f64`](../primitive-types/float-types/f64-type.md).

## Example

```rust
use std::str::FromStr;

if let Err(e) = f64::from_str("a.12") {
    println!("Failed conversion to f64: {e}");
}
```

## Trait implementations

```rust
impl Debug for ParseFloatError
impl Clone for ParseFloatError
impl StructuralPartialEq for ParseFloatError
impl PartialEq for ParseFloatError
impl Eq for ParseFloatError
impl Error for ParseFloatError
impl Display for ParseFloatError
```

Source: [`float_parse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/float_parse.rs#L111).
