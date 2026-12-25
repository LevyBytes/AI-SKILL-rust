# `non_snake_case` lint (warn by default)

The `non_snake_case` lint detects variables, methods, functions,
lifetime parameters, named fields and modules that don't have snake case names.

## Example

```rust
let MY_VALUE = 5;
```

This will produce:

```text
warning: variable `MY_VALUE` should have a snake case name
 --> lint_example.rs:2:5
  |
2 | let MY_VALUE = 5;
  |     ^^^^^^^^ help: convert the identifier to snake case: `my_value`
  |
  = note: `#[warn(non_snake_case)]` (part of `#[warn(nonstandard_style)]`) on by default
```

## Explanation

The preferred style for these identifiers is to use "snake case",
where all the characters are in lowercase, with words separated with a
single underscore, such as `my_value`.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#non-snake-case).
