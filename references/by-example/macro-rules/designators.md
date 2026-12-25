# Syntax: Designators such as `ident`, `expr` and `ty`

## Syntax

In following subsections, we will show how to define macros in Rust.
There are three basic ideas:

- Patterns and Designators
- [Overloading](overload.md)
- [Repetition](repeat.md)

## Designators

The arguments of a macro are prefixed by a dollar sign `$` and type annotated
with a *designator*:

The full example is in [designators-example.rs](../../../assets/by-example/designators-example.rs), 42 lines. It is marked `editable` upstream.

These are some of the available designators:

* `block`
* `expr` is used for expressions
* `ident` is used for variable/function names
* `item`
* `literal` is used for literal constants
* `pat` (*pattern*)
* `path`
* `stmt` (*statement*)
* `tt` (*token tree*)
* `ty` (*type*)
* `vis` (*visibility qualifier*)

For a complete list, see the [Rust Reference](../../language/macros/macros-and-macro-rules-syntax.md).

Source: [`syntax`](https://doc.rust-lang.org/1.100.1/rust-by-example/macros/syntax.html), [`designators`](https://doc.rust-lang.org/1.100.1/rust-by-example/macros/designators.html).
