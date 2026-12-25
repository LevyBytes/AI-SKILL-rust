# `unused_parens` lint (warn by default)

The `unused_parens` lint detects `if`, `match`, `while` and `return`
with parentheses; they do not need them.

## Examples

```rust
if(true) {}
```

This will produce:

```text
warning: unnecessary parentheses around `if` condition
 --> lint_example.rs:2:3
  |
2 | if(true) {}
  |   ^    ^
  |
  = note: `#[warn(unused_parens)]` (part of `#[warn(unused)]`) on by default
help: remove these parentheses
  |
2 - if(true) {}
2 + if true {}
  |
```

## Explanation

The parentheses are not needed, and should be removed. This is the
preferred style for writing these expressions.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-parens).
