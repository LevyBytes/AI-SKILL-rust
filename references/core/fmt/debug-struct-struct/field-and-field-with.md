# `DebugStruct`: `field` and `field_with`

## `field`

```rust
pub fn field(&mut self, name: &str, value: &dyn Debug) -> &mut Self
```

`impl<'a, 'b: 'a> DebugStruct<'a, 'b>`. Stable since 1.2.0.

Adds a new field to the generated struct output.

### Examples

```rust
use std::fmt;

struct Bar {
    bar: i32,
    another: String,
}

impl fmt::Debug for Bar {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_struct("Bar")
           .field("bar", &self.bar) // We add `bar` field.
           .field("another", &self.another) // We add `another` field.
           // We even add a field which doesn't exist (because why not?).
           .field("nonexistent_field", &1)
           .finish() // We're good to go!
    }
}

assert_eq!(
    format!("{:?}", Bar { bar: 10, another: "Hello World".to_string() }),
    r#"Bar { bar: 10, another: "Hello World", nonexistent_field: 1 }"#,
);
```

## `field_with`

```rust
pub fn field_with<F>(&mut self, name: &str, value_fmt: F) -> &mut Self
where
    F: FnOnce(&mut Formatter<'_>) -> Result,
```

`impl<'a, 'b: 'a> DebugStruct<'a, 'b>`. Nightly-only: `debug_closure_helpers`.

Adds a new field to the generated struct output.

This method is equivalent to [`DebugStruct::field`](#field), but formats the
value using a provided closure rather than by calling [`Debug::fmt`](../debug-trait/fmt.md).

### Examples

```rust
#![feature(debug_closure_helpers)]

use std::fmt;

struct Bar {
    bar: i32,
    another: String,
}

impl fmt::Debug for Bar {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_struct("Bar")
           // Print `bar` as a hex value
           .field_with("bar", |fmt| write!(fmt, "{:#010x}", &self.bar))
           .field("another", &self.another)
           .finish()
    }
}

assert_eq!(
    format!("{:?}", Bar { bar: 10, another: "Hello World".to_string() }),
    r#"Bar { bar: 0x0000000a, another: "Hello World" }"#,
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L156).
