# Unit literals and tuple literals

## Unit literals

Never break between the opening and closing parentheses of the `()` unit
literal. This applies even when the closing parenthesis would fall past the
maximum line width.

## Tuple literals

Use a single-line form where possible. Do not put spaces between the opening
parenthesis and the first element, or between the last element and the closing
parenthesis. Separate elements with a comma followed by a space.

Where a single-line form is not possible, write the tuple across
multiple lines, with each element of the tuple on its own block-indented line,
and use a trailing comma.

```rust
(a, b, c)

let x = (
    a_long_expr,
    another_very_long_expr,
);
```

Source: [`expressions`](https://doc.rust-lang.org/1.100.1/style-guide/expressions.html#unit-literals).
