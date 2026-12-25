# Input format: UTF-8, byte order mark, CRLF and tokenization

r[input]

r[input.syntax]

```grammar,lexer
CHAR -> [U+0000-U+D7FF U+E000-U+10FFFF] // a Unicode scalar value

ASCII -> [U+0000-U+007F]

NUL -> U+0000

EOF -> !CHAR  // End of file or input
```

r[input.intro]
This chapter describes how a source file is interpreted as a sequence of tokens.

See [Crates and source files](../crates-and-source-files.md) for a description of how programs are organised into files.

## Source encoding

r[input.encoding]

r[input.encoding.utf8]
Each source file is interpreted as a sequence of Unicode characters encoded in UTF-8.

r[input.encoding.invalid]
It is an error if the file is not valid UTF-8.

## Byte order mark removal

r[input.byte-order-mark]

If the first character in the sequence is `U+FEFF` ([BYTE ORDER MARK](https://en.wikipedia.org/wiki/Byte_order_mark#UTF-8)), it is removed.

## CRLF normalization

r[input.crlf]

Each pair of characters `U+000D` (CR) immediately followed by `U+000A` (LF) is replaced by a single `U+000A` (LF). This happens once, not repeatedly, so after the normalization, there can still exist `U+000D` (CR) immediately followed by `U+000A` (LF) in the input (e.g. if the raw input contained "CR CR LF LF").

Other occurrences of the character `U+000D` (CR) are left in place (they are treated as [whitespace](whitespace.md)).

## Shebang removal

r[input.shebang]

r[input.shebang.removal]
If a [shebang](shebang.md) is present, it is removed from the input sequence (and is therefore ignored).

## Tokenization

r[input.tokenization]

The resulting sequence of characters is then converted into tokens as described in the remainder of this chapter.

> [!NOTE]
> The standard library [`include!`](../../core/macros/include-macro.md) macro applies the following transformations to the file it reads:
>
> - Byte order mark removal.
> - CRLF normalization.
> - Shebang removal when invoked in an item context (as opposed to expression or statement contexts).
>
> The [`include_str!`](../../core/macros/include-str-and-include-bytes.md) and [`include_bytes!`](../../core/macros/include-str-and-include-bytes.md) macros do not apply these transformations.

Source: [`input-format`](https://doc.rust-lang.org/1.100.1/reference/input-format.html).
