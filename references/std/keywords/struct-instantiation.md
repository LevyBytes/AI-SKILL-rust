# Keyword `struct`: creating instances

## Instantiation

Structs can be instantiated in different ways, all of which can be mixed and
matched as needed. The most common way to make a new struct is via a constructor method such as
`new()`, but when that isn't available (or you're writing the constructor itself), struct
literal syntax is used:

```rust
# struct Foo { field1: f32, field2: String, etc: bool }
let example = Foo {
    field1: 42.0,
    field2: "blah".to_string(),
    etc: true,
};
```

It's only possible to directly instantiate a struct using struct literal syntax when all of its
fields are visible to you.

There are a handful of shortcuts provided to make writing constructors more convenient, most
common of which is the Field Init shorthand. When there is a variable and a field of the same
name, the assignment can be simplified from `field: field` into simply `field`. The following
example of a hypothetical constructor demonstrates this:

```rust
struct User {
    name: String,
    admin: bool,
}

impl User {
    pub fn new(name: String) -> Self {
        Self {
            name,
            admin: false,
        }
    }
}
```

Another shortcut for struct instantiation is available, used when you need to make a new
struct that has the same values as most of a previous struct of the same type, called struct
update syntax:

```rust
# struct Foo { field1: String, field2: () }
# let thing = Foo { field1: "".to_string(), field2: () };
let updated_thing = Foo {
    field1: "a new value".to_string(),
    ..thing
};
```

Tuple structs are instantiated in the same way as tuples themselves, except with the struct's
name as a prefix: `Foo(123, false, 0.1)`.

Empty structs are instantiated with just their name, and don't need anything else. `let thing = EmptyStruct;`

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L1631).
