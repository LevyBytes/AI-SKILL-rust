# Types: overview of built-in and user-defined types

r[type]

r[type.intro]
Every variable, item, and value in a Rust program has a type. The _type_ of a *value* defines the interpretation of the memory holding it and the operations that may be performed on the value.

r[type.builtin]
Built-in types are tightly integrated into the language, in nontrivial ways that are not possible to emulate in user-defined types.

r[type.user-defined]
User-defined types have limited capabilities.

r[type.kinds]
The list of types is:

* Primitive types:
    * [Boolean](boolean-type.md) --- `bool`
    * [Numeric](numeric-types.md) --- integer and float
    * [`char`](character-type.md)
    * [`str`](string-slice-type.md)
    * [Never](never-type.md) --- `!` --- a type with no values
* Sequence types:
    * [Tuple](tuple-types.md)
    * [Array](array-types.md)
    * [Slice](slice-types.md)
* User-defined types:
    * [Struct](struct-types.md)
    * [Enum](enumerated-types.md)
    * [Union](union-types.md)
* Function types:
    * [Functions](function-item-types.md)
    * [Closures](closure-types/closure-types.md)
* Pointer types:
    * [References](pointer-types.md#shared-references-)
    * [Raw pointers](pointer-types.md#raw-pointers-const-and-mut)
    * [Function pointers](function-pointer-types.md)
* Trait types:
    * [Trait objects](trait-objects.md)
    * [Impl trait](impl-trait-type/syntax-and-limitations.md)

Source: [`types`](https://doc.rust-lang.org/1.100.1/reference/types.html).
