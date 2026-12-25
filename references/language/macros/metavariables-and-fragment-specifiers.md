# Metavariables and fragment specifiers

r[macro.decl.meta]

r[macro.decl.meta.intro]
In the matcher, `$` _name_ `:` _fragment-specifier_ matches a Rust syntax fragment of the kind specified and binds it to the metavariable `$`_name_.

r[macro.decl.meta.specifier]
Valid fragment specifiers are:

  * `block`: a [BlockExpressionNoInnerAttributes](../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md)
  * `expr`: an [Expression](../statements-and-expressions/expressions/expressions.md)
  * `expr_2021`: an [Expression](../statements-and-expressions/expressions/expressions.md) except [UnderscoreExpression](../statements-and-expressions/expressions/underscore-expressions.md) and [ConstBlockExpression](../statements-and-expressions/expressions/block-expressions/const-blocks.md) (see macro.decl.meta.edition2024)
  * `ident`: an [IDENTIFIER_OR_KEYWORD](../lexical-structure/identifiers.md) except `_`, [RAW_IDENTIFIER](../lexical-structure/identifiers.md), or [`$crate`](hygiene.md)
  * `item`: an [Item](../items/items.md)
  * `lifetime`: a [LIFETIME_TOKEN](../lexical-structure/lifetimes-and-loop-labels.md)
  * `literal`: matches `-`<sup>?</sup>[LiteralExpression](../statements-and-expressions/expressions/literal-expressions/literal-and-boolean-literal-expressions.md)
  * `meta`: an [Attr](../attributes/attributes.md), the contents of an attribute
  * `pat`: a [Pattern](../patterns/patterns.md) (see macro.decl.meta.edition2021)
  * `pat_param`: a [PatternNoTopAlt](../patterns/patterns.md)
  * `path`: a [TypePath](../names/paths/qualified-paths.md)
  * `stmt`: a [Statement](../statements-and-expressions/statements/statements.md) without the trailing semicolon (except for item statements that require semicolons)
  * `tt`: a [TokenTree](where-macros-can-be-invoked.md) (a single [token](../lexical-structure/tokens.md) or tokens in matching delimiters `()`, `[]`, or `{}`)
  * `ty`: a [Type](../type-system/types/type-expressions.md)
  * `vis`: a possibly empty [Visibility](../names/visibility-and-privacy.md) qualifier

r[macro.decl.meta.transcription]
In the transcriber, metavariables are referred to simply by `$`_name_, since the fragment kind is specified in the matcher. Metavariables are replaced with the syntax element that matched them. Metavariables can be transcribed more than once or not at all.

r[macro.decl.meta.dollar-crate]
The keyword metavariable [`$crate`](hygiene.md) can be used to refer to the current crate.

r[macro.decl.meta.edition2021]

> [!EDITION-2021]
> Starting with the 2021 edition, `pat` fragment-specifiers match top-level or-patterns (that is, they accept [Pattern](../patterns/patterns.md)).
>
> Before the 2021 edition, they match exactly the same fragments as `pat_param` (that is, they accept [PatternNoTopAlt](../patterns/patterns.md)).
>
> The relevant edition is the one in effect for the `macro_rules!` definition.

r[macro.decl.meta.edition2024]

> [!EDITION-2024]
> Before the 2024 edition, `expr` fragment specifiers do not match [UnderscoreExpression](../statements-and-expressions/expressions/underscore-expressions.md) or [ConstBlockExpression](../statements-and-expressions/expressions/block-expressions/const-blocks.md) at the top level. They are allowed within subexpressions.
>
> The `expr_2021` fragment specifier exists to maintain backwards compatibility with editions before 2024.

Source: [`macros-by-example`](https://doc.rust-lang.org/1.100.1/reference/macros-by-example.html#metavariables).
