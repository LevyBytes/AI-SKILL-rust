# `unknown_diagnostic_attributes` lint (warn by default)

The `unknown_diagnostic_attributes` lint detects unknown diagnostic attributes.

## Example

```rust
#[diagnostic::does_not_exist]
struct Thing;
```

This will produce:

```text
warning: unknown diagnostic attribute
 --> lint_example.rs:2:15
  |
2 | #[diagnostic::does_not_exist]
  |               ^^^^^^^^^^^^^^
  |
  = note: `#[warn(unknown_diagnostic_attributes)]` (part of `#[warn(unknown_or_malformed_diagnostic_attributes)]`) on by default
```

## Explanation

It is usually a mistake to specify a diagnostic attribute that does not exist. Check the
spelling, and check the diagnostic attribute listing for the correct name. Also consider if
you are using an old version of the compiler and the attribute is only available in a newer
version. See the [reference](../../../language/attributes/diagnostics/the-diagnostic-on-unimplemented-attribute.md) for the list of diagnostic attributes.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unknown-diagnostic-attributes).
