# `special_module_name` lint (warn by default)

The `special_module_name` lint detects module
declarations for files that have a special meaning.

## Example

```rust,compile_fail
mod lib;

fn main() {
    lib::run();
}
```

This will produce:

```text
warning: found module declaration for lib.rs
 --> lint_example.rs:1:1
  |
1 | mod lib;
  | ^^^^^^^^
  |
  = note: lib.rs is the root of this crate's library target
  = help: to refer to it from other targets, use the library's name as the path
  = note: `#[warn(special_module_name)]` on by default
```

## Explanation

Cargo recognizes `lib.rs` and `main.rs` as the root of a
library or binary crate, so declaring them as modules
will lead to miscompilation of the crate unless configured
explicitly.

To access a library from a binary target within the same crate,
use `your_crate_name::` as the path instead of `lib::`:

```rust,compile_fail
// bar/src/lib.rs
fn run() {
    // ...
}

// bar/src/main.rs
fn main() {
    bar::run();
}
```

Binary targets cannot be used as libraries and so declaring
one as a module is not allowed.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#special-module-name).
