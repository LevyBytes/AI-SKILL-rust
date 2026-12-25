# Path qualifiers: `Self` for the implementing type

## `Self`

r[paths.qualifiers.type-self]

r[paths.qualifiers.type-self.intro]
`Self`, with a capital "S", is used to refer to the current type being implemented or defined. It may be used in the following situations:

r[paths.qualifiers.type-self.trait]

* In a [trait](../../items/traits/traits.md) definition, it refers to the type implementing the trait.

r[paths.qualifiers.type-self.impl]

* In an [implementation](../../items/implementations/implementations.md), it refers to the type being implemented. When implementing a tuple or unit [struct](../../items/structs.md), it also refers to the constructor in the [value namespace](../namespaces.md).

r[paths.qualifiers.type-self.type]

* In the definition of a [struct](../../items/structs.md), [enumeration](../../items/enumerations/enum-syntax-and-constructors.md), or [union](../../items/unions/unions.md), it refers to the type being defined. The definition is not allowed to be infinitely recursive (there must be an indirection).

r[paths.qualifiers.type-self.scope]
The scope of `Self` behaves similarly to a generic parameter; see the [`Self` scope](../scopes/self-scope.md#self-scope) section for more details.

r[paths.qualifiers.type-self.allowed-positions]
`Self` can only be used as the first segment, without a preceding `::`.

r[paths.qualifiers.type-self.no-generics]
The `Self` path cannot include generic arguments (as in `Self::<i32>`).

```rust
trait T {
    type Item;
    const C: i32;
    // `Self` will be whatever type that implements `T`.
    fn new() -> Self;
    // `Self::Item` will be the type alias in the implementation.
    fn f(&self) -> Self::Item;
}
struct S;
impl T for S {
    type Item = i32;
    const C: i32 = 9;
    fn new() -> Self {           // `Self` is the type `S`.
        S
    }
    fn f(&self) -> Self::Item {  // `Self::Item` is the type `i32`.
        Self::C                  // `Self::C` is the constant value `9`.
    }
}

// `Self` is in scope within the generics of a trait definition,
// to refer to the type being defined.
trait Add<Rhs = Self> {
    type Output;
    // `Self` can also reference associated items of the
    // type being implemented.
    fn add(self, rhs: Rhs) -> Self::Output;
}

struct NonEmptyList<T> {
    head: T,
    // A struct can reference itself (as long as it is not
    // infinitely recursive).
    tail: Option<Box<Self>>,
}
```

Source: [`paths`](https://doc.rust-lang.org/1.100.1/reference/paths.html#self).
