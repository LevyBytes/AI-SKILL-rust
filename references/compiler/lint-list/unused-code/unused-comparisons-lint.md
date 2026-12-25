# `unused_comparisons` lint (warn by default)

The `unused_comparisons` lint detects comparisons made useless by
limits of the types involved.

## Example

```rust
fn foo(x: u8) {
    x >= 0;
}
```

This will produce:

```text
warning: comparison is useless due to type limits
 --> lint_example.rs:3:5
  |
3 |     x >= 0;
  |     ^^^^^^
  |
  = note: `#[warn(unused_comparisons)]` on by default
```

## Explanation

A useless comparison may indicate a mistake, and should be fixed or
removed.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-comparisons).
