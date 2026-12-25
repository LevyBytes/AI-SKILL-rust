# Syntax index: type expressions

[Type expressions](../../type-system/types/type-expressions.md) are used to refer to types.

| Type                                  | Use |
|---------------------------------------|-----|
| `bool`, `u8`, `f64`, `str`, …         | [primitive types](../../type-system/types/types.md) |
| `for<…>`                              | [higher-ranked trait bounds](../../type-system/trait-and-lifetime-bounds/higher-ranked-trait-bounds.md) |
| `T: TraitA + TraitB`                  | [trait bounds](../../type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md) |
| `T: 'a + 'b`                          | [lifetime bounds](../../type-system/trait-and-lifetime-bounds/lifetime-bounds.md) |
| `T: TraitA + 'a`                      | [trait and lifetime bounds](../../type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md) |
| `T: ?Sized`                           | [relaxed trait bounds](../../type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md) |
| `[Type; len]`                         | [array types](../../type-system/types/array-types.md) |
| `(Type, …)`                           | [tuple types](../../type-system/types/tuple-types.md) |
| `[Type]`                              | [slice types](../../type-system/types/slice-types.md) |
| `(Type)`                              | [parenthesized types](../../type-system/types/type-expressions.md) |
| `impl Trait`                          | [impl trait types](../../type-system/types/impl-trait-type/abstract-return-types.md), [anonymous type parameters](../../type-system/types/impl-trait-type/anonymous-type-parameters.md) |
| `dyn Trait`                           | [trait object types](../../type-system/types/trait-objects.md) |
| `ident` `ident::…`                 | [type paths](../../type-system/types/type-expressions.md) (can refer to [structs](../../items/structs.md), [enumerations](../../items/enumerations/enum-syntax-and-constructors.md), [unions](../../items/unions/unions.md), [type aliases](../../items/type-aliases.md), [traits](../../items/traits/traits.md), [generics](../../items/generic-parameters/generic-parameters.md), etc.) |
| `Type<…>` `Trait<…>`               | [generic arguments](../../items/generic-parameters/generic-parameters.md) (e.g. `Vec<u8>`) |
| `Trait<ident = Type>`                 | [associated type bindings](../../names/paths/paths-in-expressions.md) (e.g. `Iterator<Item = T>`) |
| `Trait<ident: …>`                     | [associated type bounds](../../names/paths/paths-in-expressions.md) (e.g. `Iterator<Item: Send>`) |
| `&Type` `&mut Type`                | [reference types](../../type-system/types/pointer-types.md) |
| `*mut Type` `*const Type`          | [raw pointer types](../../type-system/types/pointer-types.md) |
| `fn(…) -> Type`                       | [function pointer types](../../type-system/types/function-pointer-types.md) |
| `_`                                   | [inferred type](../../type-system/types/inferred-type.md), [inferred const](../../items/generic-parameters/const-arguments-braces-and-inference.md) |
| `'_`                                  | [placeholder lifetime](../../type-system/lifetime-elision/lifetime-elision-in-functions.md) |
| `!`                                   | [never type](../../type-system/types/never-type.md) |

Source: [`syntax-index`](https://doc.rust-lang.org/1.100.1/reference/syntax-index.html#type-expressions).
