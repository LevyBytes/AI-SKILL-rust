# `non_camel_case_types` lint (warn by default)

The `non_camel_case_types` lint detects types, variants, traits and
type parameters that don't have camel case names.

## Example

```rust
struct my_struct;
```

This will produce:

```text
warning: type `my_struct` should have an upper camel case name
 --> lint_example.rs:2:8
  |
2 | struct my_struct;
  |        ^^^^^^^^^ help: convert the identifier to upper camel case: `MyStruct`
  |
  = note: `#[warn(non_camel_case_types)]` (part of `#[warn(nonstandard_style)]`) on by default
```

## Explanation

The preferred style for these identifiers is to use "camel case", such
as `MyStruct`, where the first letter should not be lowercase, and
should not use underscores between letters. Underscores are allowed at
the beginning and end of the identifier, as well as between
non-letters (such as `X86_64`).

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#non-camel-case-types).
