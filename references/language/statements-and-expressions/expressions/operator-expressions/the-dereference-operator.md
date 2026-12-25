# The dereference operator `*`

r[expr.deref]

r[expr.deref.syntax]

```grammar,expressions
DereferenceExpression -> `*` Expression
```

r[expr.deref.intro]
The `*` (dereference) operator is also a unary prefix operator.

r[expr.deref.result]
When applied to a [pointer](../../../type-system/types/pointer-types.md) or [`Box`](../../../special-types-and-traits/smart-pointers-cells-and-markers.md#boxt), it denotes the pointed-to location.

r[expr.deref.mut]
If the expression is of type `&mut T`, `*mut T`, or `Box<T>`, and is either a local variable, a (nested) field of a local variable or is a mutable [place expression](../place-and-value-expressions.md#place-expressions-and-value-expressions), then the resulting memory location can be assigned to.

r[expr.deref.box]
When applied to a [`Box`](../../../special-types-and-traits/smart-pointers-cells-and-markers.md#boxt), the resultant place may be [moved from](../moved-and-copied-types.md).

r[expr.deref.safety]
Dereferencing a raw pointer requires `unsafe`.

r[expr.deref.traits]
On non-pointer types `*x` is equivalent to `*std::ops::Deref::deref(&x)` in an [immutable place expression context](../place-and-value-expressions.md#mutability) and `*std::ops::DerefMut::deref_mut(&mut x)` in a mutable place expression context, except that when `*x` undergoes [temporary lifetime extension](../../../type-system/destructors/temporary-lifetime-extension-and-promotion.md), the dereferenced expression `x` also has its [temporary scope](../../../type-system/destructors/temporary-scopes-and-operands.md) extended.

```rust
# struct NoCopy;
let a = &7;
assert_eq!(*a, 7);
let b = &mut 9;
*b = 11;
assert_eq!(*b, 11);
let c = Box::new(NoCopy);
let d: NoCopy = *c;
```

```rust
// The temporary holding the result of `String::new()` is extended
// to live to the end of the block, so `x` may be used in subsequent
// statements.
let x = &*String::new();
# x;
```

```rust,compile_fail,E0716
// The temporary holding the result of `String::new()` is dropped at
// the end of the statement, so it's an error to use `y` after.
let y = &*std::ops::Deref::deref(&String::new()); // ERROR
# y;
```

Source: [`operator-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/operator-expr.html#the-dereference-operator).
