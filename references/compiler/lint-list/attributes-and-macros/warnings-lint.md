# `warnings` lint (warn by default)

The `warnings` lint allows you to change the level of other
lints which produce warnings.

## Example

```rust,compile_fail
#![deny(warnings)]
struct non_standard_name;
```

This will produce:

```text
error: type `non_standard_name` should have an upper camel case name
 --> lint_example.rs:3:8
  |
3 | struct non_standard_name;
  |        ^^^^^^^^^^^^^^^^^ help: convert the identifier to upper camel case: `NonStandardName`
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(warnings)]
  |         ^^^^^^^^
  = note: `#[deny(non_camel_case_types)]` implied by `#[deny(warnings)]`


error: struct `non_standard_name` is never constructed
 --> lint_example.rs:3:8
  |
3 | struct non_standard_name;
  |        ^^^^^^^^^^^^^^^^^
  |
  = note: `#[deny(dead_code)]` implied by `#[deny(warnings)]`
```

## Explanation

The `warnings` lint is a bit special; by changing its level, you
change every other warning that would produce a warning to whatever
value you'd like. As such, you won't ever trigger this lint in your
code directly.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#warnings).
