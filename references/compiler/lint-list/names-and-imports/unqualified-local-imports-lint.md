# `unqualified_local_imports` lint (allowed by default)

The `unqualified_local_imports` lint checks for `use` items that import a local item using a
path that does not start with `self::`, `super::`, or `crate::`.

## Example

```rust,edition2018
#![feature(unqualified_local_imports)]
#![warn(unqualified_local_imports)]

mod localmod {
    pub struct S;
}

use localmod::S;
# // We have to actually use `S`, or else the `unused` warnings suppress the lint we care about.
# pub fn main() {
#     let _x = S;
# }
```

This will produce:

```text
warning: `use` of a local item without leading `self::`, `super::`, or `crate::`
 --> lint_example.rs:8:5
  |
8 | use localmod::S;
  |     ^^^^^^^^
  |
note: the lint level is defined here
 --> lint_example.rs:2:9
  |
2 | #![warn(unqualified_local_imports)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

This lint is meant to be used with the (unstable) rustfmt setting `group_imports = "StdExternalCrate"`.
That setting makes rustfmt group `self::`, `super::`, and `crate::` imports separately from those
referring to other crates. However, rustfmt cannot know whether `use c::S;` refers to a local module `c`
or an external crate `c`, so it always gets categorized as an import from another crate.
To ensure consistent grouping of imports from the local crate, all local imports must
start with `self::`, `super::`, or `crate::`. This lint can be used to enforce that style.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#unqualified-local-imports).
