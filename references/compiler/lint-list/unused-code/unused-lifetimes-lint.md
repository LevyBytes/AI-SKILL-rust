# `unused_lifetimes` lint (allowed by default)

The `unused_lifetimes` lint detects lifetime parameters that are never
used.

## Example

```rust,compile_fail
#[deny(unused_lifetimes)]

pub fn foo<'a>() {}
```

This will produce:

```text
error: lifetime parameter `'a` never used
 --> lint_example.rs:4:12
  |
4 | pub fn foo<'a>() {}
  |           -^^- help: elide the unused lifetime
  |
note: the lint level is defined here
 --> lint_example.rs:2:8
  |
2 | #[deny(unused_lifetimes)]
  |        ^^^^^^^^^^^^^^^^
```

## Explanation

Unused lifetime parameters may signal a mistake or unfinished code.
Consider removing the parameter.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#unused-lifetimes).
