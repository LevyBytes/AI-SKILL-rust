# Literal expressions and boolean literal expressions

## Literal expressions

r[expr.literal]

r[expr.literal.syntax]

```grammar,expressions
LiteralExpression ->
      CHAR_LITERAL
    | STRING_LITERAL
    | RAW_STRING_LITERAL
    | BYTE_LITERAL
    | BYTE_STRING_LITERAL
    | RAW_BYTE_STRING_LITERAL
    | C_STRING_LITERAL
    | RAW_C_STRING_LITERAL
    | INTEGER_LITERAL
    | FLOAT_LITERAL
    | `true`
    | `false`
```

r[expr.literal.intro]
A _literal expression_ is an expression consisting of a single token, rather than a sequence of tokens, that immediately and directly denotes the value it evaluates to, rather than referring to it by name or some other evaluation rule.

r[expr.literal.const-expr]
A literal is a form of [constant expression](../../../constant-evaluation/constant-expressions.md#constant-expressions), so is evaluated (primarily) at compile time.

r[expr.literal.literal-token]
Each of the lexical [literal](../../../lexical-structure/literals/character-and-string-forms.md#literals) forms described earlier can make up a literal expression, as can the keywords `true` and `false`.

```rust
"hello";   // string type
'5';       // character type
5;         // integer type
```

r[expr.literal.string-representation]
In the descriptions below, the _string representation_ of a token is the sequence of characters from the input which matched the token's production in a *Lexer* grammar snippet.

> [!NOTE]
> This string representation never includes a character `U+000D` (CR) immediately followed by `U+000A` (LF): this pair would have been previously transformed into a single `U+000A` (LF).

## Boolean literal expressions

r[expr.literal.bool]

r[expr.literal.bool.intro]
A boolean literal expression consists of one of the keywords `true` or `false`.

r[expr.literal.bool.result]
The expression's type is the primitive [boolean type](../../../type-system/types/boolean-type.md), and its value is:

 * true if the keyword is `true`
 * false if the keyword is `false`

Source: [`literal-expr`](https://doc.rust-lang.org/1.100.1/reference/expressions/literal-expr.html).
