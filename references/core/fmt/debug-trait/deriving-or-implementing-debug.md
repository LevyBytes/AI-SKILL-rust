# `Debug`: deriving and implementing by hand

## Examples

Deriving an implementation:

```rust
#[derive(Debug)]
struct Point {
    x: i32,
    y: i32,
}

let origin = Point { x: 0, y: 0 };

assert_eq!(
    format!("The origin is: {origin:?}"),
    "The origin is: Point { x: 0, y: 0 }",
);
```

Manually implementing:

```rust
use std::fmt;

struct Point {
    x: i32,
    y: i32,
}

impl fmt::Debug for Point {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.debug_struct("Point")
         .field("x", &self.x)
         .field("y", &self.y)
         .finish()
    }
}

let origin = Point { x: 0, y: 0 };

assert_eq!(
    format!("The origin is: {origin:?}"),
    "The origin is: Point { x: 0, y: 0 }",
);
```

There are a number of helper methods on the [`Formatter`](../formatter-struct/formatter-struct.md) struct to help you with manual
implementations, such as [`debug_struct`](../formatter-struct/debug-struct.md).

Types that do not wish to use the standard suite of debug representations
provided by the `Formatter` trait (`debug_struct`, `debug_tuple`,
`debug_list`, `debug_set`, `debug_map`) can do something totally custom by
manually writing an arbitrary representation to the `Formatter`.

```rust
# use std::fmt;
# struct Point {
#     x: i32,
#     y: i32,
# }
#
impl fmt::Debug for Point {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "Point [{} {}]", self.x, self.y)
    }
}
```

`Debug` implementations using either `derive` or the debug builder API
on [`Formatter`](../formatter-struct/formatter-struct.md) support pretty-printing using the alternate flag: `{:#?}`.

Pretty-printing with `#?`:

```rust
#[derive(Debug)]
struct Point {
    x: i32,
    y: i32,
}

let origin = Point { x: 0, y: 0 };

let expected = "The origin is: Point {
    x: 0,
    y: 0,
}";
assert_eq!(format!("The origin is: {origin:#?}"), expected);
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L1053).
