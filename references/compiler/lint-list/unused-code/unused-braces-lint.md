# `unused_braces` lint (warn by default)

The `unused_braces` lint detects unnecessary braces around an
expression.

## Example

```rust
if { true } {
    // ...
}
```

This will produce:

```text
warning: unnecessary braces around `if` condition
 --> lint_example.rs:2:4
  |
2 | if { true } {
  |    ^^    ^^
  |
  = note: `#[warn(unused_braces)]` (part of `#[warn(unused)]`) on by default
help: remove these braces
  |
2 - if { true } {
2 + if true {
  |
```

## Explanation

The braces are not needed, and should be removed. This is the
preferred style for writing these expressions.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-braces).
