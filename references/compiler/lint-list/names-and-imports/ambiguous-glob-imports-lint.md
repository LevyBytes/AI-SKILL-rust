# `ambiguous_glob_imports` lint (deny by default)

The `ambiguous_glob_imports` lint detects glob imports that should report ambiguity
errors, but previously didn't do that due to rustc bugs.

## Example

```rust,ignore (needs extern crate)
// library crate `my_library`
mod mod1 { pub const C: u32 = 1; }
mod mod2 { pub const C: u32 = 2; }
pub use mod1::*;
pub use mod2::*;

// another crate using `my_library`
let c = my_library::C; // `C` is ambiguous
```

## Explanation

Previous versions of Rust compile it successfully because
ambiguous glob imports weren't preserved correctly over crate boundaries.

This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a
hard error in the future.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#ambiguous-glob-imports).
