# Types: type expressions and parenthesized types

r[type.name]

r[type.name.syntax]

```grammar,types
Type ->
      TypeNoBounds
    | ImplTraitType
    | TraitObjectType

TypeNoBounds ->
      ParenthesizedType
    | ImplTraitTypeOneBound
    | TraitObjectTypeOneBound
    | TypePath
    | TupleType
    | NeverType
    | RawPointerType
    | ReferenceType
    | ArrayType
    | SliceType
    | InferredType
    | QualifiedPathInType
    | BareFunctionType
    | MacroInvocation
```

r[type.name.intro]
A _type expression_ as defined in the Type grammar rule above is the syntax for referring to a type. It may refer to:

r[type.name.sequence]

* Sequence types ([tuple](tuple-types.md), [array](array-types.md), [slice](slice-types.md)).

r[type.name.path]

* [Type paths](../../names/paths/qualified-paths.md#paths-in-types) which can reference:
    * Primitive types ([boolean](boolean-type.md), [numeric](numeric-types.md), [`char`](character-type.md), [`str`](string-slice-type.md)).
    * Paths to an [item](../../items/items.md) ([struct](struct-types.md), [enum](enumerated-types.md), [union](union-types.md), [type alias](../../items/type-aliases.md), [trait](trait-objects.md)).
    * [`Self` path](../../names/paths/self-type.md) where `Self` is the implementing type.
    * Generic [type parameters](type-parameters.md).

r[type.name.pointer]

* Pointer types ([reference](pointer-types.md#shared-references-), [raw pointer](pointer-types.md#raw-pointers-const-and-mut), [function pointer](function-pointer-types.md)).

r[type.name.inference]

* The [inferred type](inferred-type.md) which asks the compiler to determine the type.

r[type.name.grouped]

* [Parentheses](#parenthesized-types) which are used for disambiguation.

r[type.name.trait]

* Trait types: [Trait objects](trait-objects.md) and [impl trait](impl-trait-type/syntax-and-limitations.md).

r[type.name.never]

* The [never](never-type.md) type.

r[type.name.macro-expansion]

* [Macros](../../macros/macros-and-macro-rules-syntax.md) which expand to a type expression.

## Parenthesized types

r[type.name.parenthesized]

r[type.name.parenthesized.syntax]

```grammar,types
ParenthesizedType -> `(` Type `)`
```

r[type.name.parenthesized.intro]
In some situations the combination of types may be ambiguous. Use parentheses around a type to avoid ambiguity. For example, the `+` operator for [type boundaries](../trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md) within a [reference type](pointer-types.md#shared-references-) is unclear where the boundary applies, so the use of parentheses is required. Grammar rules that require this disambiguation use the TypeNoBounds rule instead of Type.

```rust
# use std::any::Any;
type T<'a> = &'a (dyn Any + Send);
```

Source: [`types`](https://doc.rust-lang.org/1.100.1/reference/types.html#type-expressions).
