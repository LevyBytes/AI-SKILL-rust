# `ambiguous_import_visibilities` lint (warn by default)

The `ambiguous_import_visibilities` lint detects imports that should report ambiguity
errors, but previously didn't do that due to rustc bugs.

## Example

```rust,compile_fail
#![deny(unknown_lints)]
#![deny(ambiguous_import_visibilities)]
mod reexport {
    mod m {
        pub struct S {}
    }

    macro_rules! mac {
        () => { use m::S; }
    }

    pub use m::*;
    mac!();

    pub use S as Z; // ambiguous visibility
}

fn main() {
    reexport::Z {};
}
```

This will produce:

```text
error: ambiguous import visibility: pub or pub(in crate::reexport)
  --> lint_example.rs:15:13
   |
 8 |     macro_rules! mac {
...
15 |     pub use S as Z; // ambiguous visibility
   |             ^
   |
   = note: ambiguous because of a conflict between a macro-expanded name and a less macro-expanded name from outer scope during import or macro resolution
note: `S` could refer to the struct imported here
  --> lint_example.rs:9:21
   |
 9 |         () => { use m::S; }
   |                     ^^^^
...
13 |     mac!();
   |     ------ in this macro invocation
   = help: use `self::S` to refer to this struct unambiguously
note: `S` could also refer to the struct imported here
  --> lint_example.rs:12:13
   |
12 |     pub use m::*;
   |             ^^^^
   = help: use `self::S` to refer to this struct unambiguously
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #149145 <https://github.com/rust-lang/rust/issues/149145>
note: the lint level is defined here
  --> lint_example.rs:2:9
   |
 2 | #![deny(ambiguous_import_visibilities)]
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

Previous versions of Rust compile it successfully because it
fetched the glob import's visibility for `pub use S as Z` import, and ignored the private
`use m::S` import that appeared later.

This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a
hard error in the future.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#ambiguous-import-visibilities).
