# `while_true` lint (warn by default)

The `while_true` lint detects `while true { }`.

## Example

```rust,no_run
while true {

}
```

This will produce:

```text
warning: denote infinite loops with `loop { ... }`
 --> lint_example.rs:2:1
  |
2 | while true {
  | ^^^^^^^^^^ help: use `loop`
  |
  = note: `#[warn(while_true)]` on by default
```

## Explanation

`while true` should be replaced with `loop`. A `loop` expression is
the preferred way to write an infinite loop because it more directly
expresses the intent of the loop.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#while-true).
