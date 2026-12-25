# `malformed_diagnostic_filters` lint (warn by default)

The `malformed_diagnostic_filters` lint detects malformed filters in diagnostic
attributes.

## Example

```rust
#![feature(rustc_attrs)]
#![allow(internal_features)]

#[rustc_on_unimplemented(on(invalid, message = "unused"))]
trait Trait {}
```

This will produce:

```text
warning: invalid flag in `on`-clause
 --> lint_example.rs:5:29
  |
5 | #[rustc_on_unimplemented(on(invalid, message = "unused"))]
  |                             ^^^^^^^ expected one of the `crate_local`, `direct` or `from_desugaring` flags, not `invalid`
  |
  = note: `#[warn(malformed_diagnostic_filters)]` on by default
```

## Explanation

A `rustc_on_unimplemented` filter must use a supported flag, a name-value predicate,
or the `all`, `any`, and `not` predicate operators. Invalid filters are ignored.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#malformed-diagnostic-filters).
