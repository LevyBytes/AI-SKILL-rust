# `break_with_label_and_loop` lint (warn by default)

The `break_with_label_and_loop` lint detects labeled `break` expressions with
an unlabeled loop as their value expression.

## Example

```rust
'label: loop {
    break 'label loop { break 42; };
};
```

This will produce:

```text
warning: this labeled break expression is easy to confuse with an unlabeled break with a labeled value expression
 --> lint_example.rs:3:5
  |
3 |     break 'label loop { break 42; };
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(break_with_label_and_loop)]` on by default
help: wrap this expression in parentheses
  |
3 |     break 'label (loop { break 42; });
  |                  +                  +
```

## Explanation

In Rust, loops can have a label, and `break` expressions can refer to that label to
break out of specific loops (and not necessarily the innermost one). `break` expressions
can also carry a value expression, which can be another loop. A labeled `break` with an
unlabeled loop as its value expression is easy to confuse with an unlabeled break with
a labeled loop and is thus discouraged (but allowed for compatibility); use parentheses
around the loop expression to silence this warning. Unlabeled `break` expressions with
labeled loops yield a hard error, which can also be silenced by wrapping the expression
in parentheses.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#break-with-label-and-loop).
