# `invalid_doc_attributes` lint (warn by default)

The `invalid_doc_attributes` lint detects when the `#[doc(...)]` is
misused.

## Example

```rust,compile_fail
#![deny(warnings)]

pub mod submodule {
    #![doc(test(no_crate_inject))]
}
```

This will produce:

```text
error: this attribute can only be applied at the crate level
 --> lint_example.rs:5:17
  |
5 |     #![doc(test(no_crate_inject))]
  |                 ^^^^^^^^^^^^^^^
  |
  = note: read <https://doc.rust-lang.org/nightly/rustdoc/the-doc-attribute.html#at-the-crate-level> for more information
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(warnings)]
  |         ^^^^^^^^
  = note: `#[deny(invalid_doc_attributes)]` implied by `#[deny(warnings)]`
```

## Explanation

Previously, incorrect usage of the `#[doc(..)]` attribute was not
being validated. Usually these should be rejected as a hard error,
but this lint was introduced to avoid breaking any existing
crates which included them.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#invalid-doc-attributes).
