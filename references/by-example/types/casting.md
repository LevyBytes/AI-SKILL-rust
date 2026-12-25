# Types: Casting with `as`

## Types

Rust provides several mechanisms to change or define the type of primitive and
user defined types. The following sections cover:

* Casting between primitive types
* Specifying the desired type of [literals](literals.md)
* Using [type inference](inference.md)
* [Aliasing](aliasing.md) types

## Casting

Rust provides no implicit type conversion (coercion) between primitive types.
But, explicit type conversion (casting) can be performed using the `as` keyword.

Rules for converting between integral types follow C conventions generally,
except in cases where C has undefined behavior. The behavior of all casts
between integral types is well defined in Rust.

The full example is in [casting-example.rs](../../../assets/by-example/casting-example.rs), 79 lines. It is marked `editable,ignore,mdbook-runnable` upstream.

Source: [`types`](https://doc.rust-lang.org/1.100.1/rust-by-example/types.html), [`cast`](https://doc.rust-lang.org/1.100.1/rust-by-example/types/cast.html).
