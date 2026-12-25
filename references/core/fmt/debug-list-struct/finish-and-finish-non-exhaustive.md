# `DebugList`: `finish` and `finish_non_exhaustive`

## `finish_non_exhaustive`

```rust
pub fn finish_non_exhaustive(&mut self) -> Result
```

`impl<'a, 'b: 'a> DebugList<'a, 'b>`. Stable since 1.83.0.

Marks the list as non-exhaustive, indicating to the reader that there are some other
elements that are not shown in the debug representation.

### Examples

```rust
use std::fmt;

struct Foo(Vec<i32>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        // Print at most two elements, abbreviate the rest
        let mut f = fmt.debug_list();
        let mut f = f.entries(self.0.iter().take(2));
        if self.0.len() > 2 {
            f.finish_non_exhaustive()
        } else {
            f.finish()
        }
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![1, 2, 3, 4])),
    "[1, 2, ..]",
);
```

## `finish`

```rust
pub fn finish(&mut self) -> Result
```

`impl<'a, 'b: 'a> DebugList<'a, 'b>`. Stable since 1.2.0.

Finishes output and returns any error encountered.

### Examples

```rust
use std::fmt;

struct Foo(Vec<i32>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_list()
           .entries(self.0.iter())
           .finish() // Ends the list formatting.
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![10, 11])),
    "[10, 11]",
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L953).
