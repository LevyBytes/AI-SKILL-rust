# `malformed_diagnostic_attributes` lint (warn by default)

The `malformed_diagnostic_attributes` lint detects malformed diagnostic attributes.

## Example

```rust
#[diagnostic::do_not_recommend(message = "message")]
trait Trait {}
```

This will produce:

```text
warning: `#[diagnostic::do_not_recommend]` does not expect any arguments
 --> lint_example.rs:2:1
  |
2 | #[diagnostic::do_not_recommend(message = "message")]
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(malformed_diagnostic_attributes)]` (part of `#[warn(unknown_or_malformed_diagnostic_attributes)]`) on by default
```

## Explanation

It is usually a mistake to use options or syntax that is not supported. Check the spelling,
and check the diagnostic attribute listing for the correct name and syntax. Also consider if
you are using an old version of the compiler; perhaps the option or syntax is only available
in a newer version. See the [reference](../../../language/attributes/diagnostics/the-diagnostic-on-unimplemented-attribute.md) for a list of diagnostic attributes and the syntax
of each.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#malformed-diagnostic-attributes).
