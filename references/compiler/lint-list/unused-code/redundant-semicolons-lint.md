# `redundant_semicolons` lint (warn by default)

The `redundant_semicolons` lint detects unnecessary trailing
semicolons.

## Example

```rust
let _ = 123;;
```

This will produce:

```text
warning: unnecessary trailing semicolon
 --> lint_example.rs:2:13
  |
2 | let _ = 123;;
  |             ^ help: remove this semicolon
  |
  = note: `#[warn(redundant_semicolons)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

Extra semicolons are not needed, and may be removed to avoid confusion
and visual clutter.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#redundant-semicolons).
