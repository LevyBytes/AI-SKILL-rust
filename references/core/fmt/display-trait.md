# `std::fmt::Display` trait and the `std::fmt` module

## `std::fmt::Display` trait

```rust
pub trait Display: PointeeSized
```

`std::fmt::Display`, also `core::fmt::Display`.

Stable since 1.0.0.

Format trait for an empty format, `{}`.

Implementing this trait for a type will automatically implement the
[`ToString`](../../alloc/string/to-string-trait.md) trait for the type, allowing the usage
of the [`.to_string()`](../../alloc/string/to-string-trait.md#to_string) method. Prefer implementing
the `Display` trait for a type, rather than [`ToString`](../../alloc/string/to-string-trait.md).

`Display` is similar to [`Debug`](debug-trait/debug-trait.md), but `Display` is for user-facing
output, and so cannot be derived.

For more information on formatters, see [the module-level documentation](../../alloc/fmt/module-and-basic-usage.md).

### Completeness and parseability

`Display` for a type might not necessarily be a lossless or complete representation of the type.
It may omit internal state, precision, or other information the type does not consider important
for user-facing output, as determined by the type. As such, the output of `Display` might not be
possible to parse, and even if it is, the result of parsing might not exactly match the original
value.

However, if a type has a lossless `Display` implementation whose output is meant to be
conveniently machine-parseable and not just meant for human consumption, then the type may wish
to accept the same format in `FromStr`, and document that usage. Having both `Display` and
`FromStr` implementations where the result of `Display` cannot be parsed with `FromStr` may
surprise users.

### Internationalization

Because a type can only have one `Display` implementation, it is often preferable
to only implement `Display` when there is a single most "obvious" way that
values can be formatted as text. This could mean formatting according to the
"invariant" culture and "undefined" locale, or it could mean that the type
display is designed for a specific culture/locale, such as developer logs.

If not all values have a justifiably canonical textual format or if you want
to support alternative formats not covered by the standard set of possible
[formatting traits](../../alloc/fmt/formatting-traits.md#formatting-traits), the most flexible approach is display adapters: methods
like [`str::escape_default`](../primitive-types/str-type/escaping/escape-default.md) or [`Path::display`](../../std/path/path-struct/conversions/display.md) which create a wrapper
implementing `Display` to output the specific display format.

### Examples

Implementing `Display` on a type:

```rust
use std::fmt;

struct Point {
    x: i32,
    y: i32,
}

impl fmt::Display for Point {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "({}, {})", self.x, self.y)
    }
}

let origin = Point { x: 0, y: 0 };

assert_eq!(format!("The origin is: {origin}"), "The origin is: (0, 0)");
```

## `core::fmt` module

Module `std::fmt`, also `core::fmt`. Stable since 1.0.0.

Utilities for formatting and printing strings.

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L1187).
