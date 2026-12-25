# Tuple layout and closure layout

## Tuple layout

r[layout.tuple]

r[layout.tuple.def]
Tuples are laid out according to the [`Rust` representation](the-rust-representation.md#the-rust-representation).

r[layout.tuple.unit]
The exception to this is the unit tuple (`()`), which is guaranteed as a [zero-sized type](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md) to have a size of 0 and an alignment of 1.

## Closure layout

r[layout.closure]

Closures have no layout guarantees.

Source: [`type-layout`](https://doc.rust-lang.org/1.100.1/reference/type-layout.html#tuple-layout).
