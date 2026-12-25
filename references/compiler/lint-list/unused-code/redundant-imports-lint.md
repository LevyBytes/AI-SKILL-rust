# `redundant_imports` lint (allowed by default)

The `redundant_imports` lint detects imports that are redundant due to being
imported already; either through a previous import, or being present in
the prelude.

## Example

```rust,compile_fail
#![deny(redundant_imports)]
use std::option::Option::None;
fn foo() -> Option<i32> { None }
```

This will produce:

```text
error: the item `None` is imported redundantly
   --> lint_example.rs:3:5
    |
  3 | use std::option::Option::None;
    |     ^^^^^^^^^^^^^^^^^^^^^^^^^
    |
   ::: C:\a\rust\rust\library/std\src\prelude\mod.rs:166:13
    |
166 |     pub use core::prelude::rust_2024::*;
    |             ------------------------ the item `None` is already defined here
    |
note: the lint level is defined here
   --> lint_example.rs:1:9
    |
  1 | #![deny(redundant_imports)]
    |         ^^^^^^^^^^^^^^^^^
```

## Explanation

Redundant imports are unnecessary and can be removed to simplify code.
If you intended to re-export the item to make it available outside of the
module, add a visibility modifier like `pub`.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#redundant-imports).
