# `path_statements` lint (warn by default)

The `path_statements` lint detects path statements with no effect.

## Example

```rust
let x = 42;

x;
```

This will produce:

```text
warning: path statement with no effect
 --> lint_example.rs:4:1
  |
4 | x;
  | ^^
  |
  = note: `#[warn(path_statements)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

It is usually a mistake to have a statement that has no effect.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#path-statements).
