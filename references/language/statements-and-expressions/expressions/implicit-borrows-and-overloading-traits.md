# Implicit borrows and overloading traits

## Implicit borrows

r[expr.implicit-borrow]

r[expr.implicit-borrow-intro]
Certain expressions will treat an expression as a place expression by implicitly borrowing it. For example, it is possible to compare two unsized [slices](../../type-system/types/slice-types.md) for equality directly, because the `==` operator implicitly borrows its operands:

```rust
# let c = [1, 2, 3];
# let d = vec![1, 2, 3];
let a: &[i32];
let b: &[i32];
# a = &c;
# b = &d;
// ...
*a == *b;
// Equivalent form:
::std::cmp::PartialEq::eq(&*a, &*b);
```

r[expr.implicit-borrow.application]
Implicit borrows may be taken in the following expressions:

* Left operand in [method-call](method-call-expressions.md) expressions.
* Left operand in [field](field-access-expressions.md) expressions.
* Left operand in [call expressions](call-expressions.md).
* Left operand in [array indexing](array-and-slice-indexing-expressions.md#array-and-slice-indexing-expressions) expressions.
* Operand of the [dereference operator](operator-expressions/the-dereference-operator.md) (`*`).
* Operands of [comparison](operator-expressions/comparison-operators.md#comparison-operators).
* Left operands of the [compound assignment](operator-expressions/compound-assignment-and-its-operand-types.md).
* Arguments to [`format_args!`](../../../core/macros/format-args-and-const-format-args.md) except the format string.

## Overloading traits

r[expr.overload]

Many of the following operators and expressions can also be overloaded for other types using traits in `std::ops` or `std::cmp`. These traits also exist in `core::ops` and `core::cmp` with the same names.

Source: [`expressions`](https://doc.rust-lang.org/1.100.1/reference/expressions.html#implicit-borrows).
