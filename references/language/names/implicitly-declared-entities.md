# Implicitly declared entities

r[names.implicit]

r[names.implicit.list]
The following entities are implicitly defined by the language, or are introduced by compiler options and extensions:

r[names.implicit.primitive-types]

* [Language prelude](preludes/language-macro-use-and-tool-preludes.md#language-prelude):
    * [Boolean type](../type-system/types/boolean-type.md) --- `bool`
    * Textual types --- [`char`](../type-system/types/character-type.md) and [`str`](../type-system/types/string-slice-type.md)
    * [Integer types](../type-system/types/numeric-types.md#integer-types) --- `i8`, `i16`, `i32`, `i64`, `i128`, `u8`, `u16`, `u32`, `u64`, `u128`
    * [Machine-dependent integer types](../type-system/types/numeric-types.md#machine-dependent-integer-types) --- `usize` and `isize`
    * [floating-point types](../type-system/types/numeric-types.md#floating-point-types) --- `f32` and `f64`

r[names.implicit.builtin-attributes]

* [Built-in attributes](../attributes/built-in-attributes-index.md#built-in-attributes-index)

r[names.implicit.prelude]

* [Standard library prelude](preludes/standard-library-prelude.md#standard-library-prelude) items, attributes, and macros

r[names.implicit.stdlib]

* [Standard library](preludes/extern-prelude-and-no-std.md) crates in the root module

r[names.implicit.extern-prelude]

* [External crates](preludes/extern-prelude-and-no-std.md) linked by the compiler

r[names.implicit.tool-attributes]

* [Tool attributes](../attributes/active-inert-and-tool-attributes.md#tool-attributes)

r[names.implicit.lints]

* [Lints](../attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes) and [tool lint attributes](../attributes/diagnostics/tool-lint-attributes.md)

r[names.implicit.derive-helpers]

* [Derive helper attributes](../macros/derive-macro-helper-attributes.md) are valid within an item without being explicitly imported

r[names.implicit.lifetime-static]

* The [`'static`](../lexical-structure/weak-keywords.md#weak-keywords) lifetime

r[names.implicit.root]
Additionally, the crate root module does not have a name, but can be referred to with certain [path qualifiers](paths/global-paths.md#path-qualifiers) or aliases.

Source: [`names`](https://doc.rust-lang.org/1.100.1/reference/names.html#implicitly-declared-entities).
