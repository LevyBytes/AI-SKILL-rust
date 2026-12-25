# Constant promotion and temporary lifetime extension

## Constant promotion

r[destructors.scope.const-promotion]

Promotion of a value expression to a `'static` slot occurs when the expression could be written in a constant and borrowed, and that borrow could be dereferenced where the expression was originally written, without changing the runtime behavior. That is, the promoted expression can be evaluated at compile-time and the resulting value does not contain [interior mutability](../interior-mutability.md) or [destructors](destructors.md) (these properties are determined based on the value where possible, e.g. `&None` always has the type `&'static Option<_>`, as it contains nothing disallowed).

## Temporary lifetime extension

r[destructors.scope.lifetime-extension]

r[destructors.scope.lifetime-extension.intro]

> [!NOTE]
> The exact rules for temporary lifetime extension are subject to change. This is describing the current behavior only.

r[destructors.scope.lifetime-extension.let]
The temporary scopes for expressions in `let` statements are sometimes *extended* to the scope of the block containing the `let` statement. This is done when the usual temporary scope would be too small, based on certain syntactic rules. For example:

```rust
let x = &mut 0;
// Usually a temporary would be dropped by now, but the temporary for `0` lives
// to the end of the block.
println!("{}", x);
```

r[destructors.scope.lifetime-extension.static]
Lifetime extension also applies to `static` and `const` items, where it makes temporaries live until the end of the program. For example:

```rust
const C: &Vec<i32> = &Vec::new();
// Usually this would be a dangling reference as the `Vec` would only
// exist inside the initializer expression of `C`, but instead the
// borrow gets lifetime-extended so it effectively has `'static` lifetime.
println!("{:?}", C);
```

r[destructors.scope.lifetime-extension.sub-expressions]
If a [borrow](../../statements-and-expressions/expressions/operator-expressions/borrow-operators.md), [dereference](../../statements-and-expressions/expressions/operator-expressions/the-dereference-operator.md), [field](../../statements-and-expressions/expressions/field-access-expressions.md), or [tuple indexing expression](../../statements-and-expressions/expressions/tuple-and-tuple-indexing-expressions.md#tuple-indexing-expressions) has an extended temporary scope, then so does its operand. If an [indexing expression](../../statements-and-expressions/expressions/array-and-slice-indexing-expressions.md#array-and-slice-indexing-expressions) has an extended temporary scope, then the indexed expression also has an extended temporary scope.

Source: [`destructors`](https://doc.rust-lang.org/1.100.1/reference/destructors.html#constant-promotion).
