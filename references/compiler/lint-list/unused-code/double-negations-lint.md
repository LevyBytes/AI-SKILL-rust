# `double_negations` lint (warn by default)

The `double_negations` lint detects expressions of the form `--x`.

## Example

```rust
fn main() {
    let x = 1;
    let _b = --x;
}
```

This will produce:

```text
warning: use of a double negation
 --> lint_example.rs:3:14
  |
3 |     let _b = --x;
  |              ^^^
  |
  = note: the prefix `--` could be misinterpreted as a decrement operator which exists in other languages
  = note: use `-= 1` if you meant to decrement the value
  = note: `#[warn(double_negations)]` on by default
help: add parentheses for clarity
  |
3 |     let _b = -(-x);
  |               +  +
```

## Explanation

Negating something twice is usually the same as not negating it at all.
However, a double negation in Rust can easily be confused with the
prefix decrement operator that exists in many languages derived from C.
Use `-(-x)` if you really wanted to negate the value twice.

To decrement a value, use `x -= 1` instead.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#double-negations).
