# `non_ascii_idents` lint (allowed by default)

The `non_ascii_idents` lint detects non-ASCII identifiers.

## Example

```rust,compile_fail
# #![allow(unused)]
#![deny(non_ascii_idents)]
fn main() {
    let föö = 1;
}
```

This will produce:

```text
error: identifier contains non-ASCII characters
 --> lint_example.rs:4:9
  |
4 |     let föö = 1;
  |         ^^^
  |
note: the lint level is defined here
 --> lint_example.rs:2:9
  |
2 | #![deny(non_ascii_idents)]
  |         ^^^^^^^^^^^^^^^^
```

## Explanation

This lint allows projects that wish to retain the limit of only using
ASCII characters to switch this lint to "forbid" (for example to ease
collaboration or for security reasons).
See [RFC 2457](https://rust-lang.github.io/rfcs/2457-non-ascii-idents.html) for more details.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#non-ascii-idents).
