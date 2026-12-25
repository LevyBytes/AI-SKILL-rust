# `misplaced_diagnostic_attributes` lint (warn by default)

The `misplaced_diagnostic_attributes` lint detects wrongly placed diagnostic attributes.

## Example

```rust
#[diagnostic::do_not_recommend]
struct NotUserFacing;
```

This will produce:

```text
warning: the `diagnostic::do_not_recommend` attribute cannot be used on structs
 --> lint_example.rs:2:3
  |
2 | #[diagnostic::do_not_recommend]
  |   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = help: the `diagnostic::do_not_recommend` attribute can only be applied to trait impl blocks
  = note: `#[warn(misplaced_diagnostic_attributes)]` (part of `#[warn(unknown_or_malformed_diagnostic_attributes)]`) on by default
```

## Explanation

It is usually a mistake to specify a diagnostic attribute on an item it is not meant for.
For example, `#[diagnostic::do_not_recommend]` can only be placed on trait implementations,
and does nothing if placed elsewhere. See the [reference](../../../language/attributes/diagnostics/the-diagnostic-on-unimplemented-attribute.md) for a list of diagnostic
attributes and their correct positions.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#misplaced-diagnostic-attributes).
