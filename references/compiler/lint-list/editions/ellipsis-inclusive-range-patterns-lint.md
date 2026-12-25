# `ellipsis_inclusive_range_patterns` lint (warn by default)

The `ellipsis_inclusive_range_patterns` lint detects the [`...` range
pattern](../../../language/patterns/range-pattern-forms-and-bounds.md), which is deprecated.

## Example

```rust,edition2018
let x = 123;
match x {
    0...100 => {}
    _ => {}
}
```

This will produce:

```text
warning: `...` range patterns are deprecated
 --> lint_example.rs:4:6
  |
4 |     0...100 => {}
  |      ^^^ help: use `..=` for an inclusive range
  |
  = warning: this is accepted in the current edition (Rust 2018) but is a hard error in Rust 2021!
  = note: for more information, see <https://doc.rust-lang.org/edition-guide/rust-2021/warnings-promoted-to-error.html>
  = note: `#[warn(ellipsis_inclusive_range_patterns)]` (part of `#[warn(rust_2021_compatibility)]`) on by default
```

## Explanation

The `...` range pattern syntax was changed to `..=` to avoid potential
confusion with the [`..` range expression](../../../language/statements-and-expressions/expressions/range-expressions.md). Use the new form instead.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#ellipsis-inclusive-range-patterns).
