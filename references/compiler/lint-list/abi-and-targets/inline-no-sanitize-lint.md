# `inline_no_sanitize` lint (warn by default)

The `inline_no_sanitize` lint detects incompatible use of
[`#[inline(always)]`](../../../language/attributes/code-generation/the-inline-attribute.md#the-inline-attribute) and [`#[sanitize(xyz = "off")]`](../../../unstable-features/language-features/macros-and-attributes/sanitize-feature.md).

## Example

```rust
#![feature(sanitize)]

#[inline(always)]
#[sanitize(address = "off")]
fn x() {}

fn main() {
    x()
}
```

This will produce:

```text
warning: non-default `sanitize` will have no effect after inlining
 --> lint_example.rs:4:1
  |
4 | #[sanitize(address = "off")]
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
note: inlining requested here
 --> lint_example.rs:3:1
  |
3 | #[inline(always)]
  | ^^^^^^^^^^^^^^^^^
  = note: `#[warn(inline_no_sanitize)]` on by default
```

## Explanation

The use of the [`#[inline(always)]`](../../../language/attributes/code-generation/the-inline-attribute.md#the-inline-attribute) attribute prevents the
the [`#[sanitize(xyz = "off")]`](../../../unstable-features/language-features/macros-and-attributes/sanitize-feature.md) attribute from working.
Consider temporarily removing `inline` attribute.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#inline-no-sanitize).
