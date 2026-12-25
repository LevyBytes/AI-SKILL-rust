# `private_macro_use` lint (deny by default)

The `private_macro_use` lint detects private macros that are imported
with `#[macro_use]`.

## Example

```rust,ignore (needs extern crate)
// extern_macro.rs
macro_rules! foo_ { () => {}; }
use foo_ as foo;

// code.rs

#![deny(private_macro_use)]

#[macro_use]
extern crate extern_macro;

fn main() {
    foo!();
}
```

This will produce:

```text
error: cannot find macro `foo` in this scope
```

## Explanation

This lint arises from overlooking visibility checks for macros
in an external crate.

This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a
hard error in the future.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#private-macro-use).
