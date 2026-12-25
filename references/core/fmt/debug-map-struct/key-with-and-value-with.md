# `DebugMap`: `key_with` and `value_with`

## `key_with`

```rust
pub fn key_with<F>(&mut self, key_fmt: F) -> &mut Self
where
    F: FnOnce(&mut Formatter<'_>) -> Result,
```

`impl<'a, 'b: 'a> DebugMap<'a, 'b>`. Nightly-only: `debug_closure_helpers`.

Adds the key part of a new entry to the map output.

This method is equivalent to [`DebugMap::key`](key-and-value.md#key), but formats the
key using a provided closure rather than by calling [`Debug::fmt`](../debug-trait/fmt.md).

### Examples

```rust
#![feature(debug_closure_helpers)]

use std::fmt;

struct Foo(Vec<(String, i32)>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        let mut map = fmt.debug_map();
        for (k, v) in &self.0 {
            // Append "entry" to each key
            map.key_with(|fmt| write!(fmt, "entry {k}"));
            // Write values as hex
            map.value_with(|fmt| write!(fmt, "{v:#010x}"));
        }
        map.finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![("A".to_string(), 10), ("B".to_string(), 11)])),
    r#"{entry A: 0x0000000a, entry B: 0x0000000b}"#,
);
```

## `value_with`

```rust
pub fn value_with<F>(&mut self, value_fmt: F) -> &mut Self
where
    F: FnOnce(&mut Formatter<'_>) -> Result,
```

`impl<'a, 'b: 'a> DebugMap<'a, 'b>`. Nightly-only: `debug_closure_helpers`.

Adds the value part of a new entry to the map output.

This method is equivalent to [`DebugMap::value`](key-and-value.md#value), but formats the
value using a provided closure rather than by calling [`Debug::fmt`](../debug-trait/fmt.md).

### Examples

```rust
#![feature(debug_closure_helpers)]

use std::fmt;

struct Foo(Vec<(String, i32)>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        let mut map = fmt.debug_map();
        for (k, v) in &self.0 {
            // Append "entry" to each key
            map.key_with(|fmt| write!(fmt, "entry {k}"));
            // Write values as hex
            map.value_with(|fmt| write!(fmt, "{v:#010x}"));
        }
        map.finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![("A".to_string(), 10), ("B".to_string(), 11)])),
    r#"{entry A: 0x0000000a, entry B: 0x0000000b}"#,
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L1167).
