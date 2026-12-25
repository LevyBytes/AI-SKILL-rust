# Type system

- Open when the rules of one type are in question: `bool`, numbers, `char`, `str`, `!`, tuples, arrays, slices, `fn` pointers, raw pointers, `dyn Trait`, `impl Trait` or closures. [Types](types/INDEX.md).
- Open when a slice, `str` or trait object cannot be stored directly and needs a pointer. [Dynamically sized types](dynamically-sized-types.md).
- Open when the size, alignment, field order or padding of a type matters, as with `repr(C)`, `repr(u8)`, `packed`, `align` or `transparent`. [Type layout](type-layout/INDEX.md).
- Open when data is changed through a shared reference, and `UnsafeCell` must be part of the type. [Interior mutability](interior-mutability.md).
- Open when a reference with a longer lifetime is accepted where a shorter one is expected. [Subtyping and variance: where subtyping exists](subtyping.md).
- Open when a lifetime inside `&mut T`, `Cell<T>`, `fn(T)` or a struct cannot be shortened. [Variance of type constructors](variance.md).
- Open when writing `T: Trait`, `T: 'a`, `?Sized`, `for<'a> Fn(&'a T)` or `use<..>`, or when a bound is missing or unnecessary. [Trait and lifetime bounds](trait-and-lifetime-bounds/INDEX.md).
- Open when a value changes its type without `as`, such as `&mut T` to `&T` or a concrete type to `dyn Trait`, or when that conversion does not happen. [Type coercions](type-coercions/INDEX.md).
- Open when an expression never finishes, or an uninferred type becomes `!`. [Divergence and the fallback to `!`](divergence.md).
- Open when asking when a value or temporary is dropped and in which order, or when E0716 reports a temporary dropped while borrowed. [Destructors](destructors/INDEX.md).
- Open when a lifetime is left out in a signature, in `dyn Trait`, or in a `const` or `static`, and the lifetime the compiler assumes matters. [Lifetime elision](lifetime-elision/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
