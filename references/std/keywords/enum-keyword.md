# Keyword `enum`

A type that can be any one of several variants.

Enums in Rust are similar to those of other compiled languages like C, but have important
differences that make them considerably more powerful. What Rust calls enums are more commonly
known as [Algebraic Data Types](https://en.wikipedia.org/wiki/Algebraic_data_type) if you're coming from a functional programming background.
The important detail is that each enum variant can have data to go along with it.

```rust
# struct Coord;
enum SimpleEnum {
    FirstVariant,
    SecondVariant,
    ThirdVariant,
}

enum Location {
    Unknown,
    Anonymous,
    Known(Coord),
}

enum ComplexEnum {
    Nothing,
    Something(u32),
    LotsOfThings {
        usual_struct_stuff: bool,
        blah: String,
    }
}

enum EmptyEnum { }
```

The first enum shown is the usual kind of enum you'd find in a C-style language. The second
shows off a hypothetical example of something storing location data, with `Coord` being any
other type that's needed, for example a struct. The third example demonstrates the kind of
data a variant can store, ranging from nothing, to a tuple, to a struct-like variant.

Instantiating enum variants involves explicitly using the enum's name as its namespace,
followed by one of its variants. `SimpleEnum::SecondVariant` would be an example from above.
When data follows along with a variant, such as with rust's built-in [`Option`](../../core/option/option-enum/option-enum.md) type, the data
is added as the type describes, for example `Option::Some(123)`. The same follows with
struct-like variants, with things looking like `ComplexEnum::LotsOfThings { usual_struct_stuff: true, blah: "hello!".to_string(), }`. Empty Enums are similar to [`!`](../../core/primitive-types/never-type/never-type.md) in that they cannot be
instantiated at all, and are used mainly to mess with the type system in interesting ways.

For more information, take a look at the [Rust Book](../../book/enums-and-pattern-matching/defining-an-enum.md) or the [Reference](../../language/items/enumerations/enum-syntax-and-constructors.md)

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L383).
