# `DebugMap`: `entry` and `entries`

## `entry`

```rust
pub fn entry(&mut self, key: &dyn Debug, value: &dyn Debug) -> &mut Self
```

`impl<'a, 'b: 'a> DebugMap<'a, 'b>`. Stable since 1.2.0.

Adds a new entry to the map output.

### Examples

```rust
use std::fmt;

struct Foo(Vec<(String, i32)>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_map()
           .entry(&"whole", &self.0) // We add the "whole" entry.
           .finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![("A".to_string(), 10), ("B".to_string(), 11)])),
    r#"{"whole": [("A", 10), ("B", 11)]}"#,
);
```

## `entries`

```rust
pub fn entries<K, V, I>(&mut self, entries: I) -> &mut Self
where
    K: Debug,
    V: Debug,
    I: IntoIterator<Item = (K, V)>,
```

`impl<'a, 'b: 'a> DebugMap<'a, 'b>`. Stable since 1.2.0.

Adds the contents of an iterator of entries to the map output.

### Examples

```rust
use std::fmt;

struct Foo(Vec<(String, i32)>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_map()
           // We map our vec so each entries' first field will become
           // the "key".
           .entries(self.0.iter().map(|&(ref k, ref v)| (k, v)))
           .finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![("A".to_string(), 10), ("B".to_string(), 11)])),
    r#"{"A": 10, "B": 11}"#,
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L1066).
