# Traits: definition, implementation and default methods

A `trait` is a collection of methods defined for an unknown type:
`Self`. They can access other methods declared in the same trait.

Traits can be implemented for any data type. In the example below,
we define `Animal`, a group of methods. The `Animal` `trait` is
then implemented for the `Sheep` data type, allowing the use of
methods from `Animal` with a `Sheep`.

The full example is in [traits-example.rs](../../../assets/by-example/traits-example.rs), 68 lines. It is marked `editable` upstream.

Source: [`trait`](https://doc.rust-lang.org/1.100.1/rust-by-example/trait.html).
