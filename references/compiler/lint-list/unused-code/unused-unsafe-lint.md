# `unused_unsafe` lint (warn by default)

The `unused_unsafe` lint detects unnecessary use of an `unsafe` block.

## Example

```rust
unsafe {}
```

This will produce:

```text
warning: unnecessary `unsafe` block
 --> lint_example.rs:2:1
  |
2 | unsafe {}
  | ^^^^^^ unnecessary `unsafe` block
  |
  = note: `#[warn(unused_unsafe)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

If nothing within the block requires `unsafe`, then remove the
`unsafe` marker because it is not required and may cause confusion.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-unsafe).
