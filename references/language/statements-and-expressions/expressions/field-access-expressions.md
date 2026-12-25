# Field access expressions: automatic dereferencing and borrowing

r[expr.field]

r[expr.field.syntax]

```grammar,expressions
FieldExpression -> Expression `.` IDENTIFIER
```

r[expr.field.intro]
A *field expression* is a [place expression](place-and-value-expressions.md#place-expressions-and-value-expressions) that evaluates to the location of a field of a [struct](../../items/structs.md) or [union](../../items/unions/unions.md).

r[expr.field.mut]
When the operand is [mutable](place-and-value-expressions.md#mutability), the field expression is also mutable.

r[expr.field.form]
The syntax for a field expression is an expression, called the *container operand*, then a `.`, and finally an [identifier](../../lexical-structure/identifiers.md).

r[expr.field.not-method-call]
Field expressions cannot be followed by a parenthetical comma-separated list of expressions, as that is instead parsed as a [method call expression](method-call-expressions.md). That is, they cannot be the function operand of a [call expression](call-expressions.md).

> [!NOTE]
> Wrap the field expression in a [parenthesized expression](grouped-expressions.md) to use it in a call expression.
>
> ```rust
> # struct HoldsCallable<F: Fn()> { callable: F }
> let holds_callable = HoldsCallable { callable: || () };
>
> // Invalid: Parsed as calling the method "callable"
> // holds_callable.callable();
>
> // Valid
> (holds_callable.callable)();
> ```

Examples:

```rust,ignore
mystruct.myfield;
foo().x;
(Struct {a: 10, b: 20}).a;
(mystruct.function_field)() // Call expression containing a field expression
```

## Automatic dereferencing

r[expr.field.autoref-deref]

If the type of the container operand implements [`Deref`](../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#deref-and-derefmut) or [`DerefMut`](../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#deref-and-derefmut) depending on whether the operand is [mutable](place-and-value-expressions.md#mutability), it is *automatically dereferenced* as many times as necessary to make the field access possible. This process is also called *autoderef* for short.

## Borrowing

r[expr.field.borrow]

The fields of a struct or a reference to a struct are treated as separate entities when borrowing. If the struct does not implement [`Drop`](../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#drop) and is stored in a local variable, this also applies to moving out of each of its fields. This also does not apply if automatic dereferencing is done through user-defined types other than [`Box`](../../special-types-and-traits/smart-pointers-cells-and-markers.md#boxt).

```rust
struct A { f1: String, f2: String, f3: String }
let mut x: A;
# x = A {
#     f1: "f1".to_string(),
#     f2: "f2".to_string(),
#     f3: "f3".to_string()
# };
let a: &mut String = &mut x.f1; // x.f1 borrowed mutably
let b: &String = &x.f2;         // x.f2 borrowed immutably
let c: &String = &x.f2;         // Can borrow again
let d: String = x.f3;           // Move out of x.f3
```

Source: [`field-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/field-expr.html).
