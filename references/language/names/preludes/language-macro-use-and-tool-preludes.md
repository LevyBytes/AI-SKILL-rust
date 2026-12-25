# Language prelude, `macro_use` prelude and tool prelude

## Language prelude

r[names.preludes.lang]

r[names.preludes.lang.intro]
The language prelude includes names of types and attributes that are built-in to the language. The language prelude is always in scope.

r[names.preludes.lang.entities]
It includes the following:

* [Type namespace](../namespaces.md)
    * [Boolean type](../../type-system/types/boolean-type.md) --- `bool`
    * [`char`](../../type-system/types/character-type.md)
    * [`str`](../../type-system/types/string-slice-type.md)
    * [Integer types](../../type-system/types/numeric-types.md#integer-types) --- `i8`, `i16`, `i32`, `i64`, `i128`, `u8`, `u16`, `u32`, `u64`, `u128`
    * [Machine-dependent integer types](../../type-system/types/numeric-types.md#machine-dependent-integer-types) --- `usize` and `isize`
    * [floating-point types](../../type-system/types/numeric-types.md#floating-point-types) --- `f32` and `f64`
* [Macro namespace](../namespaces.md)
    * [Built-in attributes](../../attributes/built-in-attributes-index.md#built-in-attributes-index)
    * [Built-in derive macros](../../attributes/the-derive-attribute.md)

## `macro_use` prelude

r[names.preludes.macro_use]

r[names.preludes.macro_use.intro]
The `macro_use` prelude includes macros from external crates that were imported by the [`macro_use` attribute](../../macros/the-macro-use-attribute.md#the-macro_use-attribute) applied to an [`extern crate`](../../items/extern-crate-and-no-link.md).

## Tool prelude

r[names.preludes.tool]

r[names.preludes.tool.intro]
The tool prelude includes tool names for external tools in the [type namespace](../namespaces.md). See the [tool attributes](../../attributes/active-inert-and-tool-attributes.md#tool-attributes) section for more details.

Source: [`preludes`](https://doc.rust-lang.org/1.100.1/reference/names/preludes.html#language-prelude).
