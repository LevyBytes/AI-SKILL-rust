# `out_of_scope_macro_calls` lint (deny by default)

The `out_of_scope_macro_calls` lint detects `macro_rules` called when they are not in scope,
above their definition, which may happen in key-value attributes.

## Example

```rust,compile_fail
#![doc = in_root!()]

macro_rules! in_root { () => { "" } }

fn main() {}
```

This will produce:

```text
error: cannot find macro `in_root` in the current scope when looking from the crate root
 --> lint_example.rs:1:10
  |
1 | #![doc = in_root!()]
  |          ^^^^^^^ not found from the crate root
  |
  = help: import `macro_rules` with `use` to make it callable above its definition
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #124535 <https://github.com/rust-lang/rust/issues/124535>
  = note: `#[deny(out_of_scope_macro_calls)]` (part of `#[deny(future_incompatible)]`) on by default
```

## Explanation

The scope in which a `macro_rules` item is visible starts at that item and continues
below it. This is more similar to `let` than to other items, which are in scope both above
and below their definition.
Due to a bug `macro_rules` were accidentally in scope inside some key-value attributes
above their definition. The lint catches such cases.
To address the issue turn the `macro_rules` into a regularly scoped item by importing it
with `use`.

This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a
hard error in the future.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#out-of-scope-macro-calls).
