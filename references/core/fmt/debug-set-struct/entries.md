# `DebugSet`: `entries`

```rust
pub fn entries<D, I>(&mut self, entries: I) -> &mut Self
where
    D: Debug,
    I: IntoIterator<Item = D>,
```

`impl<'a, 'b: 'a> DebugSet<'a, 'b>`. Stable since 1.2.0.

Adds the contents of an iterator of entries to the set output.

## Examples

```rust
use std::fmt;

struct Foo(Vec<i32>, Vec<u32>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_set()
           .entries(self.0.iter()) // Adds the first "entry".
           .entries(self.1.iter()) // Adds the second "entry".
           .finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![10, 11], vec![12, 13])),
    "{10, 11, 12, 13}",
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L696).
