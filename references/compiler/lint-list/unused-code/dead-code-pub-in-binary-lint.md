# `dead_code_pub_in_binary` lint (allowed by default)

The `dead_code_pub_in_binary` lint detects unused `pub` items in
executable crates.

## Example

```rust,compile_fail
#![deny(dead_code_pub_in_binary)]

pub fn unused_pub_fn() {}

fn main() {}
```

This will produce:

```text
error: function `unused_pub_fn` is never used
 --> lint_example.rs:3:8
  |
3 | pub fn unused_pub_fn() {}
  |        ^^^^^^^^^^^^^
  |
  = note: in libraries, `pub` items can be used by dependent crates; in binaries, they cannot, so this `pub` item is unused
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(dead_code_pub_in_binary)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

In executable crates, `pub` items are often implementation details
rather than part of an external API. This lint helps find those items
when they are never used.

This lint only applies to executable crates. In library crates, public
items are considered part of the crate's API and are not reported by
this lint.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#dead-code-pub-in-binary).
