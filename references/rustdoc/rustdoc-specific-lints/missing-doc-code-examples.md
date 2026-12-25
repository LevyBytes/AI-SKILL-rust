# `missing_doc_code_examples`

This lint is **allowed by default** and is **nightly-only**. It detects when a documentation block
is missing a code example. For example:

```rust
#![warn(rustdoc::missing_doc_code_examples)]

/// There is no code example!
pub fn no_code_example() {}
# fn main() {}
```

The `no_code_example` function will then have the following warning:

```text
warning: Missing code example in this documentation
  --> your-crate/lib.rs:3:1
   |
LL | /// There is no code example!
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

To fix the lint, you need to add a code example into the documentation block:

```rust
/// There is no code example!
///
/// ```
/// println!("calling no_code_example...");
/// no_code_example();
/// println!("we called no_code_example!");
/// ```
pub fn no_code_example() {}
```

This lint is not emitted on the following items:

 * Impl blocks (both trait and inherent)
 * Enum variants
 * Struct/union fields
 * Type aliases, including associated types
 * Statics/constants
 * Modules (including the top-level module of a crate)
 * Foreign items from reexports (functions, statics, types, etc)

Source: [`lints`](https://doc.rust-lang.org/1.100.1/rustdoc/lints.html#missing_doc_code_examples).
