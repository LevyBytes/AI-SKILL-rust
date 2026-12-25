# `DebugMap`: `key` and `value`

## `key`

```rust
pub fn key(&mut self, key: &dyn Debug) -> &mut Self
```

`impl<'a, 'b: 'a> DebugMap<'a, 'b>`. Stable since 1.42.0.

Adds the key part of a new entry to the map output.

This method, together with `value`, is an alternative to `entry` that
can be used when the complete entry isn't known upfront. Prefer the `entry`
method when it's possible to use.

### Panics

`key` must be called before `value` and each call to `key` must be followed
by a corresponding call to `value`. Otherwise this method will panic.

### Examples

```rust
use std::fmt;

struct Foo(Vec<(String, i32)>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_map()
           .key(&"whole").value(&self.0) // We add the "whole" entry.
           .finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![("A".to_string(), 10), ("B".to_string(), 11)])),
    r#"{"whole": [("A", 10), ("B", 11)]}"#,
);
```

## `value`

```rust
pub fn value(&mut self, value: &dyn Debug) -> &mut Self
```

`impl<'a, 'b: 'a> DebugMap<'a, 'b>`. Stable since 1.42.0.

Adds the value part of a new entry to the map output.

This method, together with `key`, is an alternative to `entry` that
can be used when the complete entry isn't known upfront. Prefer the `entry`
method when it's possible to use.

### Panics

`key` must be called before `value` and each call to `key` must be followed
by a corresponding call to `value`. Otherwise this method will panic.

### Examples

```rust
use std::fmt;

struct Foo(Vec<(String, i32)>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_map()
           .key(&"whole").value(&self.0) // We add the "whole" entry.
           .finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![("A".to_string(), 10), ("B".to_string(), 11)])),
    r#"{"whole": [("A", 10), ("B", 11)]}"#,
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L1102).
