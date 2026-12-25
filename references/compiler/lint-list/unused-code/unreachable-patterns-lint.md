# `unreachable_patterns` lint (warn by default)

The `unreachable_patterns` lint detects unreachable patterns.

## Example

```rust
let x = 5;
match x {
    y => (),
    5 => (),
}
```

This will produce:

```text
warning: unreachable pattern
 --> lint_example.rs:5:5
  |
4 |     y => (),
  |     - matches any value
5 |     5 => (),
  |     ^ no value can reach this
  |
  = note: `#[warn(unreachable_patterns)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

This usually indicates a mistake in how the patterns are specified or
ordered. In this example, the `y` pattern will always match, so the
five is impossible to reach. Remember, match arms match in order, you
probably wanted to put the `5` case above the `y` case.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unreachable-patterns).
