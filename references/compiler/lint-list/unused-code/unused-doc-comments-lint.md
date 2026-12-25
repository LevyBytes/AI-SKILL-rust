# `unused_doc_comments` lint (warn by default)

The `unused_doc_comments` lint detects doc comments that aren't used
by `rustdoc`.

## Example

```rust
/// docs for x
let x = 12;
```

This will produce:

```text
warning: unused doc comment
 --> lint_example.rs:2:1
  |
2 | /// docs for x
  | ^^^^^^^^^^^^^^
3 | let x = 12;
  | ----------- rustdoc does not generate documentation for statements
  |
  = help: use `//` for a plain comment
  = note: `#[warn(unused_doc_comments)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

`rustdoc` does not use doc comments in all positions, and so the doc
comment will be ignored. Try changing it to a normal comment with `//`
to avoid the warning.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-doc-comments).
