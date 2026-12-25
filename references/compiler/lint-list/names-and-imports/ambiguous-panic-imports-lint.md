# `ambiguous_panic_imports` lint (warn by default)

The `ambiguous_panic_imports` lint detects ambiguous core and std panic imports, but
previously didn't do that due to `#[macro_use]` prelude macro import.

## Example

```rust,compile_fail
#![deny(ambiguous_panic_imports)]
#![no_std]

extern crate std;
use std::prelude::v1::*;

fn xx() {
    panic!(); // resolves to core::panic
}
```

This will produce:

```text
error: `panic` is ambiguous
  --> lint_example.rs:9:5
   |
 9 |     panic!(); // resolves to core::panic
   |     ^^^^^ ambiguous name
   |
   = note: ambiguous because of a conflict between a name from a glob import and an outer scope during import or macro resolution
note: `panic` could refer to the macro imported here
  --> lint_example.rs:6:5
   |
 6 | use std::prelude::v1::*;
   |     ^^^^^^^^^^^^^^^^^^^
   = help: consider adding an explicit import of `panic` to disambiguate
note: `panic` could also refer to the macro defined here
  --> C:\a\rust\rust\library/core\src\prelude\mod.rs:59:13
   |
59 |     pub use super::v1::*;
   |             ^^^^^^^^^
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #147319 <https://github.com/rust-lang/rust/issues/147319>
note: the lint level is defined here
  --> lint_example.rs:1:9
   |
 1 | #![deny(ambiguous_panic_imports)]
   |         ^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

Future versions of Rust will no longer accept the ambiguous resolution.

This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a hard error in the future.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#ambiguous-panic-imports).
