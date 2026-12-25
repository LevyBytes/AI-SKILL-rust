# `return` expressions

r[expr.return]

r[expr.return.syntax]

```grammar,expressions
ReturnExpression -> `return` Expression?
```

r[expr.return.intro]
Return expressions are denoted with the keyword `return`.

r[expr.return.behavior]
Evaluating a `return` expression moves its argument into the designated output location for the current function call, destroys the current function activation frame, and transfers control to the caller frame.

r[expr.return.diverging]
A `return` expression is [diverging](../../type-system/divergence.md) and has a type of [`!`](../../type-system/types/never-type.md).

An example of a `return` expression:

```rust
fn max(a: i32, b: i32) -> i32 {
    if a > b {
        return a;
    }
    return b;
}
```

Source: [`return-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/return-expr.html).
