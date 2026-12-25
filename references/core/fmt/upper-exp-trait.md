# `std::fmt::UpperExp` trait

```rust
pub trait UpperExp: PointeeSized
```

`std::fmt::UpperExp`, also `core::fmt::UpperExp`. Stable since 1.0.0.

`E` formatting.

The `UpperExp` trait should format its output in scientific notation with an upper-case `E`.

For more information on formatters, see [the module-level documentation](../../alloc/fmt/module-and-basic-usage.md).

## Examples

Basic usage with `f64`:

```rust
let x = 42.0; // 42.0 is '4.2E1' in scientific notation

assert_eq!(format!("{x:E}"), "4.2E1");
```

Implementing `UpperExp` on a type:

```rust
use std::fmt;

struct Length(i32);

impl fmt::UpperExp for Length {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let val = f64::from(self.0);
        fmt::UpperExp::fmt(&val, f) // delegate to f64's implementation
    }
}

let l = Length(100);

assert_eq!(
    format!("l in scientific notation is: {l:E}"),
    "l in scientific notation is: 1E2"
);

assert_eq!(
    format!("l in scientific notation is: {l:05E}"),
    "l in scientific notation is: 001E2"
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

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L1593).
