# Lifetimes in Functions

Ignoring [elision](elision.md), function signatures with lifetimes have a few constraints:

* any reference *must* have an annotated lifetime.
* any reference being returned *must* have the same lifetime as an input or
be `static`.

Additionally, note that returning references without input is banned if it
would result in returning references to invalid data. The following example shows
off some valid forms of functions with lifetimes:

The full example is in [lifetimes-in-functions-example.rs](../../../assets/by-example/lifetimes-in-functions-example.rs), 42 lines. It is marked `editable` upstream.

## See also:

[Functions](../functions/functions.md)

Source: [`fn`](https://doc.rust-lang.org/1.100.1/rust-by-example/scope/lifetime/fn.html).
