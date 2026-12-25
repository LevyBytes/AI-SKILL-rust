# `ineffective_unstable_reexports` lint (deny by default)

The `ineffective_unstable_reexports` lint detects `#[unstable]`
attributes on re-exports where the attribute does not make the
re-exported path unstable.

## Example

```rust,compile_fail
#![feature(staged_api)]
#![stable(feature = "test", since = "1.0.0")]

#[stable(feature = "test", since = "1.0.0")]
pub struct S;

#[unstable(feature = "reexport", issue = "none")]
pub use self::S as T;

fn main() {}
```

This will produce:

```text
error: `#[unstable]` does not make this re-exported path unstable
 --> lint_example.rs:8:9
  |
8 | pub use self::S as T;
  |         ^^^^^^^
  |
  = note: `#[deny(ineffective_unstable_reexports)]` on by default
```

## Explanation

`#[unstable]` on a re-export does not make a stable path unstable
re-exports inside unstable modules are already on an unstable path

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#ineffective-unstable-reexports).
