# Operator Overloading with `Add`

In Rust, many of the operators can be overloaded via traits. That is, some operators can
be used to accomplish different tasks based on their input arguments. This is possible
because operators are syntactic sugar for method calls. For example, the `+` operator in
`a + b` calls the `add` method (as in `a.add(b)`). This `add` method is part of the `Add`
trait. Hence, the `+` operator can be used by any implementor of the `Add` trait.

A list of the traits, such as `Add`, that overload operators can be found in [`core::ops`](../../core/ops/ops-module.md).

The full example is in [operator-overloading-example.rs](../../../assets/by-example/operator-overloading-example.rs), 41 lines. It is marked `editable` upstream.

## See Also

[Add](../../core/ops/arithmetic-operators/add-trait.md), [Syntax Index](../../book/appendix/operators.md)

Source: [`ops`](https://doc.rust-lang.org/1.100.1/rust-by-example/trait/ops.html).
