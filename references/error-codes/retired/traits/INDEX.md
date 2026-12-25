# Retired error codes: traits and implementations

- Open when older compiler output shows E0192 for `impl !Trait` on a trait that is not an auto trait. [Retired error code E0192: a negative impl on an ordinary trait](e0192.md).
- Open when older compiler output shows E0205 for `Copy` on an enum that holds a `Vec` or another type without it. [Retired error code E0205: `Copy` on an enum with a variant that is not `Copy`](e0205.md).
- Open when older compiler output shows E0329 for `F::BAR` or `Self::BAR`, which old compilers read only through a concrete type. [Retired error code E0329: an associated constant through a type parameter](e0329.md).
- Open when older compiler output shows E0376 for `CoerceUnsized` or `DispatchFromDyn` implemented on something other than structs. [Retired error code E0376: `CoerceUnsized` between types that are not structs](e0376.md).
- Open when older compiler output shows E0399 for an impl that sets a defaulted associated type and keeps the default methods. [Retired error code E0399: an overridden associated type without its default methods](e0399.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
