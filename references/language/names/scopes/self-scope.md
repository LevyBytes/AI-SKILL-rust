# `Self` scope

r[names.scopes.self]

r[names.scopes.self.intro]
Although [`Self`](../paths/self-type.md) is a keyword with special meaning, it interacts with name resolution in a way similar to normal names.

r[names.scopes.self.def-scope]
The implicit `Self` type in the definition of a [struct](../../items/structs.md), enum, [union](../../items/unions/unions.md), [trait](../../items/traits/traits.md), or [implementation](../../items/implementations/implementations.md) is treated similarly to a [generic parameter](generic-parameter-scopes-and-shadowing.md#generic-parameter-scopes), and is in scope in the same way as a generic type parameter.

r[names.scopes.self.impl-scope]
The implicit `Self` constructor in the value [namespace](../namespaces.md) of an [implementation](../../items/implementations/implementations.md) is in scope within the body of the implementation (the implementation's [associated items](../../items/associated-items/associated-items.md)).

```rust
// Self type within struct definition.
struct Recursive {
    f1: Option<Box<Self>>
}

// Self type within generic parameters.
struct SelfGeneric<T: Into<Self>>(T);

// Self value constructor within an implementation.
struct ImplExample();
impl ImplExample {
    fn example() -> Self { // Self type
        Self() // Self value constructor
    }
}
```

Source: [`scopes`](https://doc.rust-lang.org/1.100.1/reference/names/scopes.html#self-scope).
