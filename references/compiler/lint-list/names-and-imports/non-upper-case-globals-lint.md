# `non_upper_case_globals` lint (warn by default)

The `non_upper_case_globals` lint detects static items that don't have
uppercase identifiers.

## Example

```rust
static max_points: i32 = 5;
```

This will produce:

```text
warning: static variable `max_points` should have an upper case name
 --> lint_example.rs:2:8
  |
2 | static max_points: i32 = 5;
  |        ^^^^^^^^^^ help: convert the identifier to upper case: `MAX_POINTS`
  |
  = note: `#[warn(non_upper_case_globals)]` (part of `#[warn(nonstandard_style)]`) on by default
```

## Explanation

The preferred style is for static item names to use all uppercase
letters such as `MAX_POINTS`.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#non-upper-case-globals).
