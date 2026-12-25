# `std::fmt::Octal` trait

```rust
pub trait Octal: PointeeSized
```

`std::fmt::Octal`, also `core::fmt::Octal`. Stable since 1.0.0.

`o` formatting.

The `Octal` trait should format its output as a number in base-8.

For primitive signed integers (`i8` to `i128`, and `isize`),
negative values are formatted as the two’s complement representation.

The alternate flag, `#`, adds a `0o` in front of the output.

For more information on formatters, see [the module-level documentation](../../alloc/fmt/module-and-basic-usage.md).

## Examples

Basic usage with `i32`:

```rust
let x = 42; // 42 is '52' in octal

assert_eq!(format!("{x:o}"), "52");
assert_eq!(format!("{x:#o}"), "0o52");

assert_eq!(format!("{:o}", -16), "37777777760");
```

Implementing `Octal` on a type:

```rust
use std::fmt;

struct Length(i32);

impl fmt::Octal for Length {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let val = self.0;

        fmt::Octal::fmt(&val, f) // delegate to i32's implementation
    }
}

let l = Length(9);

assert_eq!(format!("l as octal is: {l:o}"), "l as octal is: 11");

assert_eq!(format!("l as octal is: {l:#06o}"), "l as octal is: 0o0011");
```

## `fmt`

```rust
fn fmt(&self, f: &mut Formatter<'_>) -> Result
```

Required. Stable since 1.0.0.

Formats the value using the given formatter.

### Errors

[When to return `Err`: only when the `Formatter` returns it](display-fmt.md#errors).

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L1263).
