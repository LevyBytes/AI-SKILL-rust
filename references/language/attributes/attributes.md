# Attributes: inner and outer syntax, `unsafe(...)` and the kinds of attributes

r[attributes]

r[attributes.syntax]

```grammar,attributes
InnerAttribute -> `#` `!` `[` Attr `]`

OuterAttribute -> `#` `[` Attr `]`

Attr ->
      SimplePath AttrInput?
    | `unsafe` `(` SimplePath AttrInput? `)`

AttrInput ->
      DelimTokenTree
    | `=` Expression
```

r[attributes.intro]
An _attribute_ is a general, free-form metadatum that is interpreted according to name, convention, language, and compiler version. Attributes are modeled on Attributes in [ECMA-335](https://www.ecma-international.org/publications-and-standards/standards/ecma-335/), with the syntax coming from [ECMA-334](https://www.ecma-international.org/publications-and-standards/standards/ecma-334/) \(C#).

r[attributes.inner]
_Inner attributes_ apply to the form that the attribute is declared within.

> [!EXAMPLE]
> ```rust
> // General metadata applied to the enclosing module or crate.
> #![crate_type = "lib"]
>
> // Inner attribute applies to the entire function.
> fn some_unused_variables() {
>   #![allow(unused_variables)]
>
>   let x = ();
>   let y = ();
>   let z = ();
> }
> ```

r[attributes.outer]
_Outer attributes_ apply to the form that follows the attribute.

> [!EXAMPLE]
> ```rust
> // A function marked as a unit test
> #[test]
> fn test_foo() {
>     /* ... */
> }
>
> // A conditionally-compiled module
> #[cfg(target_os = "linux")]
> mod bar {
>     /* ... */
> }
>
> // A lint attribute used to suppress a warning/error
> #[allow(non_camel_case_types)]
> type int8_t = i8;
> ```

r[attributes.input]
The attribute consists of a path to the attribute, followed by an optional delimited token tree whose interpretation is defined by the attribute. Attributes other than macro attributes also allow the input to be an equals sign (`=`) followed by an expression. See the [meta item syntax](meta-item-attribute-syntax.md) below for more details.

r[attributes.safety]
An attribute may be unsafe to apply. To avoid undefined behavior when using these attributes, certain obligations that cannot be checked by the compiler must be met. To assert these have been, the attribute is wrapped in `unsafe(..)`, e.g. `#[unsafe(no_mangle)]`.

The following attributes are unsafe:

* [`export_name`](../application-binary-interface/the-export-name-attribute.md)
* [`link_section`](../application-binary-interface/the-link-section-attribute.md)
* [`naked`](code-generation/the-naked-attribute.md#the-naked-attribute)
* [`no_mangle`](../application-binary-interface/the-no-mangle-attribute.md)

r[attributes.kind]
Attributes can be classified into the following kinds:

* [Built-in attributes](built-in-attributes-index.md#built-in-attributes-index)
* [Proc macro attributes](../macros/an-attribute-macro-and-what-it-does.md)
* [Derive macro helper attributes](../macros/derive-macro-helper-attributes.md)
* [Tool attributes](active-inert-and-tool-attributes.md#tool-attributes)

r[attributes.allowed-position]
Attributes may be applied to many forms in the language:

* All [item declarations](../items/items.md) accept outer attributes while [external blocks](../items/external-blocks/external-blocks.md), [functions](../items/functions/functions.md), [implementations](../items/implementations/implementations.md), and [modules](../items/modules.md) accept inner attributes.
* Most [statements](../statements-and-expressions/statements/statements.md) accept outer attributes (see [Expression Attributes](../statements-and-expressions/expressions/expression-attributes.md#expression-attributes) for limitations on expression statements).
* [Block expressions](../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md) accept outer and inner attributes, but only when they are the outer expression of an [expression statement](../statements-and-expressions/statements/expression-statements.md#expression-statements) or the final expression of another block expression.
* [Enum](../items/enumerations/enum-syntax-and-constructors.md) variants and [struct](../items/structs.md) and [union](../items/unions/unions.md) fields accept outer attributes.
* [Match expression arms](../statements-and-expressions/expressions/match-expressions/scrutinee-and-arms.md) accept outer attributes.
* [Generic lifetime or type parameter](../items/generic-parameters/generic-parameters.md) accept outer attributes.
* Expressions accept outer attributes in limited situations, see [Expression Attributes](../statements-and-expressions/expressions/expression-attributes.md#expression-attributes) for details.
* [Function](../items/functions/functions.md), [closure](../statements-and-expressions/expressions/closure-expressions.md) and [function pointer](../type-system/types/function-pointer-types.md) parameters accept outer attributes. This includes attributes on variadic parameters denoted with `...` in function pointers and [external blocks](../items/external-blocks/variadic-functions.md).
* [Inline assembly](../inline-assembly/supported-architectures-and-example.md) template strings and operands accept outer attributes. Only certain attributes are accepted semantically; for details, see [asm.attributes.supported-attributes](../inline-assembly/cfg-attributes-on-templates-and-operands.md).

Source: [`attributes`](https://doc.rust-lang.org/1.100.1/reference/attributes.html).
