# `DebugTuple`: `field` and `field_with`

## `field`

```rust
pub fn field(&mut self, value: &dyn Debug) -> &mut Self
```

`impl<'a, 'b: 'a> DebugTuple<'a, 'b>`. Stable since 1.2.0.

Adds a new field to the generated tuple struct output.

### Examples

```rust
use std::fmt;

struct Foo(i32, String);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_tuple("Foo")
           .field(&self.0) // We add the first field.
           .field(&self.1) // We add the second field.
           .finish() // We're good to go!
    }
}

assert_eq!(
    format!("{:?}", Foo(10, "Hello World".to_string())),
    r#"Foo(10, "Hello World")"#,
);
```

## `field_with`

```rust
pub fn field_with<F>(&mut self, value_fmt: F) -> &mut Self
where
    F: FnOnce(&mut Formatter<'_>) -> Result,
```

`impl<'a, 'b: 'a> DebugTuple<'a, 'b>`. Nightly-only: `debug_closure_helpers`.

Adds a new field to the generated tuple struct output.

This method is equivalent to [`DebugTuple::field`](#field), but formats the
value using a provided closure rather than by calling [`Debug::fmt`](../debug-trait/fmt.md).

### Examples

```rust
#![feature(debug_closure_helpers)]

use std::fmt;

struct Foo(i32, String);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_tuple("Foo")
            // Print the first field as a hex value
            .field_with(|fmt| write!(fmt, "{:#010x}", &self.0))
            .field(&self.1)
            .finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(10, "Hello World".to_string())),
    r#"Foo(0x0000000a, "Hello World")"#,
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L381).
