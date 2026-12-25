# `overflowing_literals` lint (deny by default)

The `overflowing_literals` lint detects literals out of range for their type.

## Example

```rust,compile_fail
let x: u8 = 1000;
```

This will produce:

```text
error: literal out of range for `u8`
 --> lint_example.rs:2:13
  |
2 | let x: u8 = 1000;
  |             ^^^^
  |
  = note: the literal `1000` does not fit into the type `u8` whose range is `0..=255`
  = note: `#[deny(overflowing_literals)]` on by default
```

## Explanation

It is usually a mistake to use a literal that overflows its type
Change either the literal or its type such that the literal is
within the range of its type.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#overflowing-literals).
