# Keyword `struct`: named fields, tuple structs, unit structs and style conventions

A type that is composed of other types.

Structs in Rust come in three flavors: Structs with named fields, tuple structs, and unit
structs.

```rust
struct Regular {
    field1: f32,
    field2: String,
    pub field3: bool
}

struct Tuple(u32, String);

struct Unit;
```

Regular structs are the most commonly used. Each field defined within them has a name and a
type, and once defined can be accessed using `example_struct.field` syntax. The fields of a
struct share its mutability, so `foo.bar = 2;` would only be valid if `foo` was mutable. Adding
`pub` to a field makes it visible to code in other modules, as well as allowing it to be
directly accessed and modified.

Tuple structs are similar to regular structs, but its fields have no names. They are used like
tuples, with deconstruction possible via `let TupleStruct(x, y) = foo;` syntax. For accessing
individual variables, the same syntax is used as with regular tuples, namely `foo.0`, `foo.1`,
etc, starting at zero.

Unit structs are most commonly used as marker. They have a size of zero bytes, but unlike empty
enums they can be instantiated, making them isomorphic to the unit type `()`. Unit structs are
useful when you need to implement a trait on something, but don't need to store any data inside
it.

## Style conventions

Structs are always written in UpperCamelCase, with few exceptions. While the trailing comma on a
struct's list of fields can be omitted, it's usually kept for convenience in adding and
removing fields down the line.

For more information on structs, take a look at the [Rust Book](../../book/structs/defining-a-struct-and-creating-instances.md) or the
[Reference](../../language/items/structs.md).

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1631).
