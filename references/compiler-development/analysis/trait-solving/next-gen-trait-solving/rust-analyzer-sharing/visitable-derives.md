# rust-analyzer: `TypeVisitable_Generic` and `GenericTypeVisitable` derives

## Derived Traits

- [`trait TypeVisitable` and `TypeVisitable_Generic`](shared-crates-and-type-ir.md)
- [`trait TypeFoldable` and `TypeFoldable_Generic`](shared-crates-and-type-ir.md)
- [`trait Lift` and `Lift_Generic`](shared-crates-and-type-ir.md)
- [`trait GenericTypeVisitable`](shared-crates-and-type-ir.md)

These traits are used heavily in `rustc_type_ir`, their associated macros
primarily exist to reduce the amount of boilerplate otherwise required to implement `Lift`,
`TypeFoldable`, `TypeVisitable` and `GenericTypeVisitable`.

## `trait TypeVisitable` and `TypeVisitable_Generic`

This trait requires a struct or enum implements the method `visit_with(...)`,
which in turn will transfer control to `TypeVisitor`, this can be
[seen in detail here](https://github.com/rust-lang/rust/blob/0913b18e489ac1011b580e31fa5559654be12bfc/compiler/rustc_type_ir/src/visit.rs#L62).

While ostensibly similar due to their names, `TypeVisitable_Generic` and
[`GenericTypeVisitable`](shared-crates-and-type-ir.md) they implement two different visiting systems.

- `TypeVisitable_Generic` means: derive the ordinary `TypeVisitable` trait
  generically over an `Interner`.
- `GenericTypeVisitable` means: derive the separate `GenericTypeVisitable` trait
  used by non-nightly consumers such as rust-analyzer.

### `TypeVisitable_Generic`

It visits the value's fields in declaration order, delegating each field to that
field's own `TypeVisitable<I>` implementation.
The traversal can stop early if the visitor returns a residual result.

Use `#[type_visitable(ignore)]` to ignore a field; it will not be part of the
traversal and will not need to implement `TypeVisitable<I>`.
This should only be used when the field does not need to be traversed.

## `trait GenericTypeVisitable`

This a separate more general traversal trait purely used by `rust-analyzer`.
The visitor type is a parameter of the trait rather than a parameter of the method,
and visiting neither returns a result nor supports short-circuiting.

As such a struct or enum can derive both `TypeVisitable_Generic` and `GenericTypeVisitable`

There is intentionally no ignore attribute.
The traversal must visit every field.
This is a soundness requirement for rust-analyzer's use of the traversal
when tracing and garbage-collecting interned types.

Source: [`sharing-crates-with-rust-analyzer`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/solve/sharing-crates-with-rust-analyzer.md#derived-traits).
