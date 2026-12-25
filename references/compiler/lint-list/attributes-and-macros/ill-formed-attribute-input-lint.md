# `ill_formed_attribute_input` lint (deny by default)

The `ill_formed_attribute_input` lint detects ill-formed attribute
inputs that were previously accepted and used in practice.

## Example

```rust,compile_fail
#[inline = "this is not valid"]
fn foo() {}
```

This will produce:

```text
error: valid forms for the attribute are `inline`, `inline(always)`, and `inline(never)`
 --> lint_example.rs:2:3
  |
2 | #[inline = "this is not valid"]
  |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #57571 <https://github.com/rust-lang/rust/issues/57571>
  = note: `#[deny(ill_formed_attribute_input)]` (part of `#[deny(future_incompatible)]`) on by default
```

## Explanation

Previously, inputs for many built-in attributes weren't validated and
nonsensical attribute inputs were accepted. After validation was
added, it was determined that some existing projects made use of these
invalid forms. This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this
to a hard error in the future. See [issue #57571](https://github.com/rust-lang/rust/issues/57571) for more details.

Check the [attribute reference](../../../language/attributes/attributes.md) for details on the valid inputs for
attributes.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#ill-formed-attribute-input).
