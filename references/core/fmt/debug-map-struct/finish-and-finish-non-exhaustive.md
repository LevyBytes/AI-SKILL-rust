# `DebugMap`: `finish` and `finish_non_exhaustive`

## `finish_non_exhaustive`

```rust
pub fn finish_non_exhaustive(&mut self) -> Result
```

`impl<'a, 'b: 'a> DebugMap<'a, 'b>`. Stable since 1.83.0.

Marks the map as non-exhaustive, indicating to the reader that there are some other
entries that are not shown in the debug representation.

### Examples

```rust
use std::fmt;

struct Foo(Vec<(String, i32)>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        // Print at most two elements, abbreviate the rest
        let mut f = fmt.debug_map();
        let mut f = f.entries(self.0.iter().take(2).map(|&(ref k, ref v)| (k, v)));
        if self.0.len() > 2 {
            f.finish_non_exhaustive()
        } else {
            f.finish()
        }
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![
        ("A".to_string(), 10),
        ("B".to_string(), 11),
        ("C".to_string(), 12),
    ])),
    r#"{"A": 10, "B": 11, ..}"#,
);
```

## `finish`

```rust
pub fn finish(&mut self) -> Result
```

`impl<'a, 'b: 'a> DebugMap<'a, 'b>`. Stable since 1.2.0.

Finishes output and returns any error encountered.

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
           .entries(self.0.iter().map(|&(ref k, ref v)| (k, v)))
           .finish() // Ends the map formatting.
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![("A".to_string(), 10), ("B".to_string(), 11)])),
    r#"{"A": 10, "B": 11}"#,
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L1337).
