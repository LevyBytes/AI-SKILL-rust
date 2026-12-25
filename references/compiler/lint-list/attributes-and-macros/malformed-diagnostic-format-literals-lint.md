# `malformed_diagnostic_format_literals` lint (warn by default)

The `malformed_diagnostic_format_literals` lint detects malformed diagnostic format
literals.

## Example

```rust
#[diagnostic::on_unimplemented(message = "{Self}} does not implement `Trait`")]
trait Trait {}
```

This will produce:

```text
warning: unmatched `}` found
 --> lint_example.rs:2:42
  |
2 | #[diagnostic::on_unimplemented(message = "{Self}} does not implement `Trait`")]
  |                                          ^^^^^^^-^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |                                                 |
  |                                                 unmatched `}`
  |
  = note: `#[warn(malformed_diagnostic_format_literals)]` (part of `#[warn(unknown_or_malformed_diagnostic_attributes)]`) on by default
```

## Explanation

The `#[diagnostic::on_unimplemented]` attribute accepts string literal values that are
similar to `format!`'s string literal. See the [reference](../../../language/attributes/diagnostics/the-diagnostic-on-unimplemented-attribute.md) for details on what is permitted
in this string literal.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#malformed-diagnostic-format-literals).
