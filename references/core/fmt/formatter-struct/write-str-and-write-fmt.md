# `Formatter`: `write_str` and `write_fmt`

## `write_str`

```rust
pub fn write_str(&mut self, data: &str) -> Result
```

`impl<'a> Formatter<'a>`. Stable since 1.0.0.

Writes some data to the underlying buffer contained within this
formatter.

### Examples

```rust
use std::fmt;

struct Foo;

impl fmt::Display for Foo {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        formatter.write_str("Foo")
        // This is equivalent to:
        // write!(formatter, "Foo")
    }
}

assert_eq!(format!("{Foo}"), "Foo");
assert_eq!(format!("{Foo:0>8}"), "Foo");
```

## `write_fmt`

```rust
pub fn write_fmt(&mut self, fmt: Arguments<'_>) -> Result
```

`impl<'a> Formatter<'a>`. Stable since 1.0.0.

Glue for usage of the [`write!`](../../macros/write-macro.md) macro with implementors of this trait.

This method should generally not be invoked manually, but rather through
the [`write!`](../../macros/write-macro.md) macro itself.

Writes some formatted information into this instance.

### Examples

```rust
use std::fmt;

struct Foo(i32);

impl fmt::Display for Foo {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        formatter.write_fmt(format_args!("Foo {}", self.0))
    }
}

assert_eq!(format!("{}", Foo(-1)), "Foo -1");
assert_eq!(format!("{:0>8}", Foo(2)), "Foo 2");
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L2099).
