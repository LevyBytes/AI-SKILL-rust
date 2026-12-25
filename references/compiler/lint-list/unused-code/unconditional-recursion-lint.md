# `unconditional_recursion` lint (warn by default)

The `unconditional_recursion` lint detects functions that cannot
return without calling themselves.

## Example

```rust
fn foo() {
    foo();
}
```

This will produce:

```text
warning: function cannot return without recursing
 --> lint_example.rs:2:1
  |
2 | fn foo() {
  | ^^^^^^^^ cannot return without recursing
3 |     foo();
  |     ----- recursive call site
  |
  = help: a `loop` may express intention better if this is on purpose
  = note: `#[warn(unconditional_recursion)]` on by default
```

## Explanation

It is usually a mistake to have a recursive call that does not have
some condition to cause it to terminate. If you really intend to have
an infinite loop, using a `loop` expression is recommended.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unconditional-recursion).
