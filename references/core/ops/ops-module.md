# `std::ops` module: which operators can be overloaded

Module `std::ops`, also `core::ops`.

Stable since 1.0.0.

Overloadable operators.

Implementing these traits allows you to overload certain operators.

Some of these traits are imported by the prelude, so they are available in
every Rust program. Only operators backed by traits can be overloaded. For
example, the addition operator (`+`) can be overloaded through the [`Add`](arithmetic-operators/add-trait.md)
trait, but since the assignment operator (`=`) has no backing trait, there
is no way of overloading its semantics. Additionally, this module does not
provide any mechanism to create new operators. If traitless overloading or
custom operators are required, you should look toward macros to extend
Rust's syntax.

Implementations of operator traits should be unsurprising in their
respective contexts, keeping in mind their usual meanings and
[operator precedence](../../language/statements-and-expressions/expressions/expression-precedence.md#expression-precedence). For example, when implementing [`Mul`](arithmetic-operators/mul-trait.md#mul), the operation
should have some resemblance to multiplication (and share expected
properties like associativity).

Note that the `&&` and `||` operators are currently not supported for
overloading. Due to their short circuiting nature, they require a different
design from traits for other operators like [`BitAnd`](bitwise-operators/bit-and-trait.md). Designs for them are
under discussion.

Many of the operators take their operands by value. In non-generic
contexts involving built-in types, this is usually not a problem.
However, using these operators in generic code, requires some
attention if values have to be reused as opposed to letting the operators
consume them. One option is to occasionally use [`clone`](../clone/clone-trait/clone-and-clone-from.md#clone).
Another option is to rely on the types involved providing additional
operator implementations for references. For example, for a user-defined
type `T` which is supposed to support addition, it is probably a good
idea to have both `T` and `&T` implement the traits [`Add<T>`](arithmetic-operators/add-trait.md) and
[`Add<&T>`](arithmetic-operators/add-trait.md) so that generic code can be written without unnecessary
cloning.

Source: [`ops`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/mod.rs).
