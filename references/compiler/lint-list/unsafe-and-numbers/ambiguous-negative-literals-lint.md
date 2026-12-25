# `ambiguous_negative_literals` lint (allowed by default)

The `ambiguous_negative_literals` lint checks for cases that are
confusing between a negative literal and a negation that's not part
of the literal.

## Example

```rust,compile_fail
# #![deny(ambiguous_negative_literals)]
# #![allow(unused)]
-1i32.abs(); // equals -1, while `(-1i32).abs()` equals 1
```

This will produce:

```text
error: `-` has lower precedence than method calls, which might be unexpected
 --> lint_example.rs:4:1
  |
4 | -1i32.abs(); // equals -1, while `(-1i32).abs()` equals 1
  | ^^^^^^^^^^^
  |
  = note: e.g. `-4.abs()` equals `-4`; while `(-4).abs()` equals `4`
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(ambiguous_negative_literals)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: add parentheses around the `-` and the literal to call the method on a negative literal
  |
4 | (-1i32).abs(); // equals -1, while `(-1i32).abs()` equals 1
  | +     +
help: add parentheses around the literal and the method call to keep the current behavior
  |
4 | -(1i32.abs()); // equals -1, while `(-1i32).abs()` equals 1
  |  +          +
```

## Explanation

Method calls take precedence over unary precedence. Setting the
precedence explicitly makes the code clearer and avoid potential bugs.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#ambiguous-negative-literals).
