# `unused_visibilities` lint (warn by default)

The `unused_visibilities` lint detects visibility qualifiers (like `pub`)
on a `const _` item.

## Example

```rust
pub const _: () = {};
```

This will produce:

```text
warning: visibility qualifiers have no effect on `const _` declarations
 --> lint_example.rs:2:1
  |
2 | pub const _: () = {};
  | ^^^ help: remove the qualifier
  |
  = note: `const _` does not declare a name, so there is nothing for the qualifier to apply to
  = note: `#[warn(unused_visibilities)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

These qualifiers have no effect, as `const _` items are unnameable.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-visibilities).
