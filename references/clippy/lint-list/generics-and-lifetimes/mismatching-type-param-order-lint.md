# `clippy::mismatching_type_param_order` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.63.0.

Message: type parameter positioned inconsistently between type def and impl block

## What it does

Checks for type parameters which are positioned inconsistently between
a type definition and impl block. Specifically, a parameter in an impl
block which has the same name as a parameter in the type def, but is in
a different place.

## Why is this bad?

Type parameters are determined by their position rather than name.
Naming type parameters inconsistently may cause you to refer to the
wrong type parameter.

## Limitations

This lint only applies to impl blocks with simple generic params, e.g.
`A`. If there is anything more complicated, such as a tuple, it will be
ignored.

## Example

```rust,no_run
struct Foo<A, B> {
    x: A,
    y: B,
}
// inside the impl, B refers to Foo::A
impl<B, A> Foo<B, A> {}
```

Use instead:

```rust,no_run
struct Foo<A, B> {
    x: A,
    y: B,
}
impl<A, B> Foo<A, B> {}
```

Source: [`mismatching_type_param_order.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/mismatching_type_param_order.rs#L8).
