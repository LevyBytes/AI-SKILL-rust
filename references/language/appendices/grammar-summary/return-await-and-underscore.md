# Expressions summary: grammar of `return`, `await` and `_` expressions

```grammar,expressions
ReturnExpression -> `return` Expression?
```

```grammar,expressions
AwaitExpression -> Expression `.` `await`
```

```grammar,expressions
UnderscoreExpression -> `_`
```

Source: [`grammar`](https://doc.rust-lang.org/1.100.1/reference/grammar.html#expressions-summary).
