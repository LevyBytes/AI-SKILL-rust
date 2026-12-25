# `unsafe_attr_outside_unsafe` lint (allowed by default)

The `unsafe_attr_outside_unsafe` lint detects a missing unsafe keyword
on attributes considered unsafe.

## Example

```rust,edition2021
#![warn(unsafe_attr_outside_unsafe)]

#[no_mangle]
extern "C" fn foo() {}

fn main() {}
```

This will produce:

```text
warning: unsafe attribute used without unsafe
 --> lint_example.rs:3:3
  |
3 | #[no_mangle]
  |   ^^^^^^^^^ usage of unsafe attribute
  |
  = warning: this is accepted in the current edition (Rust 2021) but is a hard error in Rust 2024!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2024/unsafe-attributes.html>
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![warn(unsafe_attr_outside_unsafe)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: wrap the attribute in `unsafe(...)`
  |
3 | #[unsafe(no_mangle)]
  |   +++++++         +
```

## Explanation

Some attributes (e.g. `no_mangle`, `export_name`, `link_section` -- see
[issue #82499](https://github.com/rust-lang/rust/issues/82499) for a more complete list) are considered "unsafe" attributes.
An unsafe attribute must only be used inside unsafe(...).

This lint can automatically wrap the attributes in `unsafe(...)` , but this
obviously cannot verify that the preconditions of the `unsafe`
attributes are fulfilled, so that is still up to the user.

The lint is currently "allow" by default, but that might change in the
future.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#unsafe-attr-outside-unsafe).
