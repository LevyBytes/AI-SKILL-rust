# Type Conversions

- Open when weighing field-by-field conversion against casts and transmutes. [Type Conversions: rebuilding a struct by hand](type-conversions.md).
- Open when asking where the compiler converts implicitly, and why that never helps to match a trait. [Coercions](coercions.md).
- Open when asking in which order `value.foo()` tries by-value, autoref, deref and unsizing. [The Dot Operator: Method lookup through auto-ref and deref](method-lookup-through-auto-ref-and-deref.md).
- Open when `.clone()` on `&T` returns a reference, or a derived `Clone` behaves unexpectedly. [How `clone` resolves with and without a bound](how-clone-resolves-with-and-without-a-bound.md).
- Open when converting pointers, integers or slices explicitly, and asking what length a cast slice has. [Casts with `as`](casts.md).
- Open when reinterpreting the bits of a value, and avoiding the ways it causes undefined behavior. [Transmutes with `mem::transmute`](transmutes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
