# `std::fmt::LowerExp` trait

```rust
pub trait LowerExp: PointeeSized
```

`std::fmt::LowerExp`, also `core::fmt::LowerExp`. Stable since 1.0.0.

`e` formatting.

The `LowerExp` trait should format its output in scientific notation with a lower-case `e`.

For more information on formatters, see [the module-level documentation](../../alloc/fmt/module-and-basic-usage.md).

## Examples

Basic usage with `f64`:

```rust
let x = 42.0; // 42.0 is '4.2e1' in scientific notation

assert_eq!(format!("{x:e}"), "4.2e1");
```

Implementing `LowerExp` on a type:

```rust
use std::fmt;

struct Length(i32);

impl fmt::LowerExp for Length {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let val = f64::from(self.0);
        fmt::LowerExp::fmt(&val, f) // delegate to f64's implementation
    }
}

let l = Length(100);

assert_eq!(
    format!("l in scientific notation is: {l:e}"),
    "l in scientific notation is: 1e2"
);

assert_eq!(
    format!("l in scientific notation is: {l:05e}"),
    "l in scientific notation is: 001e2"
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

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L1542).
