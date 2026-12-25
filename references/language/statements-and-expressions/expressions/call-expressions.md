# Call expressions

r[expr.call]

r[expr.call.syntax]

```grammar,expressions
CallExpression -> Expression `(` CallParams? `)`

CallParams -> Expression ( `,` Expression )* `,`?
```

r[expr.call.intro]
A *call expression* calls a function. The syntax of a call expression is an expression, called the *function operand*, followed by a parenthesized comma-separated list of expression, called the *argument operands*.

r[expr.call.convergence]
If the function eventually returns, then the expression completes.

r[expr.call.trait]
For [non-function types](../../type-system/types/function-item-types.md), the expression `f(...)` uses the method on one of the following traits based on the function operand:

- [`Fn`](../../../core/ops/closure-traits/fn-trait.md) or [`AsyncFn`](../../../core/ops/closure-traits/async-fn-trait.md) --- shared reference.
- [`FnMut`](../../../core/ops/closure-traits/fn-mut-trait.md) or [`AsyncFnMut`](../../../core/ops/closure-traits/async-fnmut-trait.md) --- mutable reference.
- [`FnOnce`](../../../core/ops/closure-traits/fn-once-trait.md) or [`AsyncFnOnce`](../../../core/ops/closure-traits/async-fnonce-trait.md) --- value.

r[expr.call.autoref-deref]
An automatic borrow will be taken if needed. The function operand will also be [automatically dereferenced](field-access-expressions.md#automatic-dereferencing) as required.

Some examples of call expressions:

```rust
# fn add(x: i32, y: i32) -> i32 { 0 }
let three: i32 = add(1i32, 2i32);
let name: &'static str = (|| "Rust")();
```

Source: [`call-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/call-expr.html).
