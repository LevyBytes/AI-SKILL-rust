# Custom Types: Structures

## Custom Types

Rust custom data types are formed mainly through the two keywords:

* `struct`: define a structure
* `enum`: define an enumeration

Constants can also be created via the `const` and `static` keywords.

## Structures

There are three types of structures ("structs") that can be created using the
`struct` keyword:

* Tuple structs, which are, basically, named tuples.
* The classic [C structs](<https:/en.wikipedia.org/wiki/Struct_(C_programming_language)>)
* Unit structs, which are field-less, are useful for generics.

The full example is in [structures-example.rs](../../../assets/by-example/structures-example.rs), 76 lines. It is marked `editable` upstream.

### Activity

1. Add a function `rect_area` which calculates the area of a `Rectangle` (try
   using nested destructuring).
2. Add a function `square` which takes a `Point` and a `f32` as arguments, and
   returns a `Rectangle` with its top left corner on the point, and a width and
   height corresponding to the `f32`.

### See also

[`attributes`](../attributes/attributes.md), [raw identifiers](../raw-identifiers.md) and [destructuring](../flow-of-control/destructuring-tuples.md)

Source: [`custom_types`](https://doc.rust-lang.org/1.100.1/rust-by-example/custom_types.html), [`structs`](https://doc.rust-lang.org/1.100.1/rust-by-example/custom_types/structs.html).
