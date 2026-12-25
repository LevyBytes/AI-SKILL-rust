# `DebugTuple`: `finish` and `finish_non_exhaustive`

## `finish_non_exhaustive`

```rust
pub fn finish_non_exhaustive(&mut self) -> Result
```

`impl<'a, 'b: 'a> DebugTuple<'a, 'b>`. Stable since 1.83.0.

Marks the tuple struct as non-exhaustive, indicating to the reader that there are some
other fields that are not shown in the debug representation.

### Examples

```rust
use std::fmt;

struct Foo(i32, String);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_tuple("Foo")
           .field(&self.0)
           .finish_non_exhaustive() // Show that some other field(s) exist.
    }
}

assert_eq!(
    format!("{:?}", Foo(10, "secret!".to_owned())),
    "Foo(10, ..)",
);
```

## `finish`

```rust
pub fn finish(&mut self) -> Result
```

`impl<'a, 'b: 'a> DebugTuple<'a, 'b>`. Stable since 1.2.0.

Finishes output and returns any error encountered.

### Examples

```rust
use std::fmt;

struct Foo(i32, String);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_tuple("Foo")
           .field(&self.0)
           .field(&self.1)
           .finish() // You need to call it to "finish" the
                     // tuple formatting.
    }
}

assert_eq!(
    format!("{:?}", Foo(10, "Hello World".to_string())),
    r#"Foo(10, "Hello World")"#,
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L464).
