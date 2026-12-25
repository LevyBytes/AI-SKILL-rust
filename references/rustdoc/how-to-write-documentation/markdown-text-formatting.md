# Markdown in doc comments: CommonMark, strikethrough and smart punctuation

## Markdown

`rustdoc` uses the [CommonMark Markdown specification](https://commonmark.org/). You might be
interested in taking a look at their website to see what's possible:

 - [CommonMark quick reference](https://commonmark.org/help/)
 - [current spec](https://spec.commonmark.org/current/)

In addition to the standard CommonMark syntax, `rustdoc` supports several
extensions:

## Strikethrough

Text may be rendered with a horizontal line through the center by wrapping the
text with one or two tilde characters on each side:

```text
An example of ~~strikethrough text~~. You can also use ~single tildes~.
```

This example will render as:

> An example of ~~strikethrough text~~. You can also use ~single tildes~.

This follows the [GitHub Strikethrough extension](https://github.github.com/gfm/#strikethrough-extension-).

## Smart punctuation

Some ASCII punctuation sequences will be automatically turned into fancy Unicode
characters:

| ASCII sequence | Unicode |
|----------------|---------|
| `--`           | –       |
| `---`          | - |
| `...`          | …       |
| `"`            | “ or ”, depending on context |
| `'`            | ‘ or ’, depending on context |

So, no need to manually enter those Unicode characters!

Source: [`how-to-write-documentation`](https://doc.rust-lang.org/1.100.1/rustdoc/how-to-write-documentation.html#markdown).
