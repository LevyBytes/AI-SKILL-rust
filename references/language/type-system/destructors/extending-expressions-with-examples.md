# Extending based on expressions, with expressions with extended temporary scopes

## Extending based on expressions

r[destructors.scope.lifetime-extension.exprs]

r[destructors.scope.lifetime-extension.exprs.extending]
For a let statement with an initializer, an *extending expression* is an expression which is one of the following:

* The initializer expression.
* The operand of an extending [borrow](../../statements-and-expressions/expressions/operator-expressions/borrow-operators.md) expression.
* The [super operands](../../statements-and-expressions/expressions/super-macros.md) of an extending [super macro call](../../statements-and-expressions/expressions/super-macros.md) expression.
* The operand(s) of an extending [array](../../statements-and-expressions/expressions/array-expressions.md#array-expressions), [cast](../../statements-and-expressions/expressions/operator-expressions/casts/type-cast-expressions.md), [braced struct](../../statements-and-expressions/expressions/struct-expressions.md), or [tuple](../../statements-and-expressions/expressions/tuple-and-tuple-indexing-expressions.md#tuple-expressions) expression.
* The arguments to an extending [tuple struct](../types/struct-types.md) or [tuple enum variant](../types/enumerated-types.md) constructor expression.
* The final expression of an extending [block expression](../../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md) except for an [async block expression](../../statements-and-expressions/expressions/block-expressions/async-blocks.md).
* The final expression of an extending [`if`](../../statements-and-expressions/expressions/if-expressions/if-conditions-and-branches.md) expression's consequent, `else if`, or `else` block.
* An arm expression of an extending [`match`](../../statements-and-expressions/expressions/match-expressions/scrutinee-and-arms.md) expression.

> [!NOTE]
> The desugaring of a [destructuring assignment](../../statements-and-expressions/expressions/operator-expressions/destructuring-assignment-syntax-and-desugaring.md) makes its assigned value operand (the RHS) an extending expression within a newly-introduced block. For details, see [expr.assign.destructure.tmp-ext](../../statements-and-expressions/expressions/operator-expressions/temporaries-in-destructuring-assignment.md).

So the borrow expressions in `&mut 0`, `(&1, &mut 2)`, and `Some(&mut 3)` are all extending expressions. The borrows in `&0 + &1` and `f(&mut 0)` are not.

r[destructors.scope.lifetime-extension.exprs.borrows]
The operand of an extending [borrow](../../statements-and-expressions/expressions/operator-expressions/borrow-operators.md) expression has its [temporary scope](temporary-scopes-and-operands.md) [extended](temporary-lifetime-extension-and-promotion.md).

r[destructors.scope.lifetime-extension.exprs.super-macros]
The [super temporaries](../../statements-and-expressions/expressions/super-macros.md) of an extending [super macro call](../../statements-and-expressions/expressions/super-macros.md) expression have their [scopes](temporary-scopes-and-operands.md) [extended](temporary-lifetime-extension-and-promotion.md).

> [!NOTE]
> `rustc` does not treat [array repeat operands](../../statements-and-expressions/expressions/array-expressions.md) of extending [array](../types/array-types.md) expressions as extending expressions. Whether it should is an open question.
>
> For details, see [Rust issue #146092](https://github.com/rust-lang/rust/issues/146092).

## Examples

Here are some examples where expressions have extended temporary scopes:

```rust,edition2024
# use core::pin::pin;
# use core::sync::atomic::{AtomicU64, Ordering::Relaxed};
# static X: AtomicU64 = AtomicU64::new(0);
# #[derive(Debug)] struct S;
# impl Drop for S { fn drop(&mut self) { X.fetch_add(1, Relaxed); } }
# const fn temp() -> S { S }
let x = &temp(); // Operand of borrow.
# x;
let x = &raw const *&temp(); // Operand of raw borrow.
# assert_eq!(X.load(Relaxed), 0);
let x = &temp() as &dyn Send; // Operand of cast.
# x;
let x = (&*&temp(),); // Operand of tuple constructor.
# x;
struct W<T>(T);
let x = W(&temp()); // Argument to tuple struct constructor.
# x;
let x = Some(&temp()); // Argument to tuple enum variant constructor.
# x;
let x = { [Some(&temp())] }; // Final expr of block.
# x;
let x = const { &temp() }; // Final expr of `const` block.
# x;
let x = unsafe { &temp() }; // Final expr of `unsafe` block.
# x;
let x = if true { &temp() } else { &temp() };
//              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
//           Final exprs of `if`/`else` blocks.
# x;
let x = match () { _ => &temp() }; // `match` arm expression.
# x;
let x = pin!(temp()); // Super operand of super macro call expression.
# x;
let x = pin!({ &mut temp() }); // As above.
# x;
let x = format_args!("{:?}", temp()); // As above.
# x;
//
// All of the temporaries above are still live here.
# assert_eq!(0, X.load(Relaxed));
```

Source: [`destructors`](https://doc.rust-lang.org/1.100.1/reference/destructors.html#extending-based-on-expressions).
