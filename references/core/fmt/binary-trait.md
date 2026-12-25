# `std::fmt::Binary` trait

```rust
pub trait Binary: PointeeSized
```

`std::fmt::Binary`, also `core::fmt::Binary`. Stable since 1.0.0.

`b` formatting.

The `Binary` trait should format its output as a number in binary.

For primitive signed integers ([`i8`](../primitive-types/integer-types/signed-types.md) to [`i128`](../primitive-types/integer-types/c-abi-compatibility.md), and [`isize`](../primitive-types/integer-types/signed-types.md)),
negative values are formatted as the two’s complement representation.

The alternate flag, `#`, adds a `0b` in front of the output.

For more information on formatters, see [the module-level documentation](../../alloc/fmt/module-and-basic-usage.md).

## Examples

Basic usage with [`i32`](../primitive-types/integer-types/signed-types.md):

```rust
let x = 42; // 42 is '101010' in binary

assert_eq!(format!("{x:b}"), "101010");
assert_eq!(format!("{x:#b}"), "0b101010");

assert_eq!(format!("{:b}", -16), "11111111111111111111111111110000");
```

Implementing `Binary` on a type:

```rust
use std::fmt;

struct Length(i32);

impl fmt::Binary for Length {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let val = self.0;

        fmt::Binary::fmt(&val, f) // delegate to i32's implementation
    }
}

let l = Length(107);

assert_eq!(format!("l as binary is: {l:b}"), "l as binary is: 1101011");

assert_eq!(
    // Note that the `0b` prefix added by `#` is included in the total width, so we
    // need to add two to correctly display all 32 bits.
    format!("l as binary is: {l:#034b}"),
    "l as binary is: 0b00000000000000000000000001101011"
);
```

## `fmt`

```rust
fn fmt(&self, f: &mut Formatter<'_>) -> Result
```

Required. Stable since 1.0.0.

Formats the value using the given formatter.

### Errors

[When to return `Err`: only when the `Formatter` returns it](display-fmt.md#errors).

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L1322).
