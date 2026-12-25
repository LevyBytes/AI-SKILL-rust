# `clippy::doc_link_code` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.87.0.

Message: link with code back-to-back with other code

## What it does

Checks for links with code directly adjacent to code text:
`` [`MyItem`]`<`[`u32`]`>` ``.

## Why is this bad?

It can be written more simply using HTML-style `<code>` tags.

## Example

```rust,no_run
//! [`first`](x)`second`
```

Use instead:

```rust,no_run
//! <code>[first](x)second</code>
```

Source: [`doc/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/doc/mod.rs#L187).
