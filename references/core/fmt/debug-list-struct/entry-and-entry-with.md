# `DebugList`: `entry` and `entry_with`

## `entry`

```rust
pub fn entry(&mut self, entry: &dyn Debug) -> &mut Self
```

`impl<'a, 'b: 'a> DebugList<'a, 'b>`. Stable since 1.2.0.

Adds a new entry to the list output.

### Examples

```rust
use std::fmt;

struct Foo(Vec<i32>, Vec<u32>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_list()
           .entry(&self.0) // We add the first "entry".
           .entry(&self.1) // We add the second "entry".
           .finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![10, 11], vec![12, 13])),
    "[[10, 11], [12, 13]]",
);
```

## `entry_with`

```rust
pub fn entry_with<F>(&mut self, entry_fmt: F) -> &mut Self
where
    F: FnOnce(&mut Formatter<'_>) -> Result,
```

`impl<'a, 'b: 'a> DebugList<'a, 'b>`. Nightly-only: `debug_closure_helpers`.

Adds a new entry to the list output.

This method is equivalent to [`DebugList::entry`](#entry), but formats the
entry using a provided closure rather than by calling [`Debug::fmt`](../debug-trait/fmt.md).

### Examples

```rust
#![feature(debug_closure_helpers)]

use std::fmt;

struct Foo(Vec<i32>, Vec<u32>);

impl fmt::Debug for Foo {
    fn fmt(&self, fmt: &mut fmt::Formatter<'_>) -> fmt::Result {
        fmt.debug_list()
           .entry(&self.0)
           // Print the second member as a set
           .entry_with(|fmt| fmt.debug_set().entries(&self.1).finish())
           .finish()
    }
}

assert_eq!(
    format!("{:?}", Foo(vec![10, 11], vec![12, 13])),
    "[[10, 11], {12, 13}]",
);
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L846).
