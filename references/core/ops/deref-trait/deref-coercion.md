# `Deref`: deref coercion

## Deref coercion

If `T` implements `Deref<Target = U>`, and `v` is a value of type `T`, then:

* In immutable contexts, `*v` (where `T` is neither a reference nor a raw
  pointer) is equivalent to `*Deref::deref(&v)`.
* Values of type `&T` are coerced to values of type `&U`
* `T` implicitly implements all the methods of the type `U` which take the
  `&self` receiver.

For more details, visit [the chapter in *The Rust Programming Language*](../../../book/smart-pointers/deref/following-the-reference-to-the-value.md)
as well as the reference sections on [the dereference operator](../../../language/statements-and-expressions/expressions/operator-expressions/the-dereference-operator.md),
[method resolution](../../../language/statements-and-expressions/expressions/method-call-expressions.md), and [type coercions](../../../language/type-system/type-coercions/coercion-sites-in-lets-arguments-and-fields.md).

Source: [`deref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/deref.rs#L139).
