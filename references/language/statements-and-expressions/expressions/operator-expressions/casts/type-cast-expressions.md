# Type cast expressions: which casts `as` allows

r[expr.as]

r[expr.as.syntax]

```grammar,expressions
TypeCastExpression -> Expression `as` TypeNoBounds
```

r[expr.as.intro]
A type cast expression is denoted with the binary operator `as`.

r[expr.as.result]
Executing an `as` expression casts the value on the left-hand side to the type on the right-hand side.

An example of an `as` expression:

```rust
# fn sum(values: &[f64]) -> f64 { 0.0 }
# fn len(values: &[f64]) -> i32 { 0 }
fn average(values: &[f64]) -> f64 {
    let sum: f64 = sum(values);
    let size: f64 = len(values) as f64;
    sum / size
}
```

r[expr.as.coercions]
`as` can be used to explicitly perform [coercions](../../../../type-system/type-coercions/coercion-sites-in-lets-arguments-and-fields.md), as well as the following additional casts. Any cast that does not fit either a coercion rule or an entry in the table is a compiler error. Here `*T` means either `*const T` or `*mut T`. `m` stands for optional `mut` in reference types and `mut` or `const` in pointer types.

| Type of `e`           | `U`                   | Cast performed by `e as U`                            |
|-----------------------|-----------------------|-------------------------------------------------------|
| Integer or Float type | Integer or Float type | [Numeric cast](numeric-casts-between-integers-and-from-floats.md)                       |
| Enumeration           | Integer type          | [Enum cast](enum-bool-char-and-u8-casts.md)                             |
| `bool` or `char`      | Integer type          | [Primitive to integer cast](enum-bool-char-and-u8-casts.md) |
| `u8`                  | `char`                | [`u8` to `char` cast](enum-bool-char-and-u8-casts.md)             |
| `*T`                  | `*V` (when [compatible](pointer-casts-between-sized-and-slice-types.md)) | [Pointer to pointer cast](pointer-casts-between-sized-and-slice-types.md) |
| `*T` where `T: Sized` | Integer type          | [Pointer to address cast](pointer-and-address-casts.md)     |
| Integer type          | `*V` where `V: Sized` | [Address to pointer cast](pointer-and-address-casts.md)     |
| `&m₁ [T; n]`          | `*m₂ T` [^lessmut]    | Array to pointer cast                                 |
| `*m₁ [T; n]`          | `*m₂ T` [^lessmut]    | Array to pointer cast                                 |
| [Function item](../../../../type-system/types/function-item-types.md)       | [Function pointer](../../../../type-system/types/function-pointer-types.md)    | Function item to function pointer cast                |
| [Function item](../../../../type-system/types/function-item-types.md)       | `*V` where `V: Sized` | Function item to pointer cast                         |
| [Function item](../../../../type-system/types/function-item-types.md)       | Integer               | Function item to address cast                         |
| [Function pointer](../../../../type-system/types/function-pointer-types.md)    | `*V` where `V: Sized` | Function pointer to pointer cast                      |
| [Function pointer](../../../../type-system/types/function-pointer-types.md)    | Integer               | Function pointer to address cast                      |
| Closure [^no-capture] | Function pointer      | Closure to function pointer cast                      |

[^lessmut]: Only when `m₁` is `mut` or `m₂` is `const`. Casting `mut` reference/pointer to `const` pointer is allowed.
[^no-capture]: Only closures that do not capture (close over) any local variables can be cast to function pointers.

Source: [`operator-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/operator-expr.html#type-cast-expressions).
