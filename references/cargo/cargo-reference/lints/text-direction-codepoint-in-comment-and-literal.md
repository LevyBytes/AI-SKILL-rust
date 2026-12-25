# `text_direction_codepoint_in_comment` and `text_direction_codepoint_in_literal`

## `text_direction_codepoint_in_comment`

- Group: `correctness`
- Level: `deny`
- Minimal [`package.rust-version`](../the-manifest-format/rust-version/field-and-its-uses.md): `1.79.0`

### What it does

Detects Unicode codepoints in manifest comments that change the visual representation of text on screen
in a way that does not correspond to their on memory representation.

### Why is this bad?

Unicode allows changing the visual flow of text on screen
in order to support scripts that are written right-to-left,
but a specially crafted comment can make code that will be compiled appear to be part of a comment,
depending on the software used to read the code.
To avoid potential problems or confusion,
such as in CVE-2021-42574,
by default we deny their use.

## `text_direction_codepoint_in_literal`

- Group: `correctness`
- Level: `deny`
- Minimal [`package.rust-version`](../the-manifest-format/rust-version/field-and-its-uses.md): `1.79.0`

### What it does

Detects Unicode codepoints in literals in manifests that change the visual representation of text on screen
in a way that does not correspond to their on memory representation.

### Why is this bad?

Unicode allows changing the visual flow of text on screen
in order to support scripts that are written right-to-left,
but a specially crafted literal can make code that will be compiled appear to be part of a literal,
depending on the software used to read the code.
To avoid potential problems or confusion,
such as in CVE-2021-42574,
by default we deny their use.

Source: [`lints`](https://doc.rust-lang.org/1.100.1/cargo/reference/lints.html#text_direction_codepoint_in_comment).
