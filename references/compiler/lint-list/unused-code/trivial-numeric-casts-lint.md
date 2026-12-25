# `trivial_numeric_casts` lint (allowed by default)

The `trivial_numeric_casts` lint detects trivial numeric casts of types
which could be removed.

## Example

```rust,compile_fail
#![deny(trivial_numeric_casts)]
let x = 42_i32 as i32;
```

This will produce:

```text
error: trivial numeric cast: `i32` as `i32`
 --> lint_example.rs:3:9
  |
3 | let x = 42_i32 as i32;
  |         ^^^^^^^^^^^^^
  |
  = help: cast can be replaced by coercion; this might require a temporary variable
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(trivial_numeric_casts)]
  |         ^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

A trivial numeric cast is a cast of a numeric type to the same numeric
type. This type of cast is usually unnecessary.

This lint is "allow" by default because there are situations, such as
with FFI interfaces or complex type aliases, where it triggers
incorrectly, or in situations where it will be more difficult to
clearly express the intent. It may be possible that this will become a
warning in the future, possibly with an explicit syntax for coercions
providing a convenient way to work around the current issues.
See [RFC 401 (coercions)](https://rust-lang.github.io/rfcs/0401-coercions.html), [RFC 803 (type ascription)](https://rust-lang.github.io/rfcs/0803-type-ascription.html) and
[RFC 3307 (remove type ascription)](https://rust-lang.github.io/rfcs/3307-de-rfc-type-ascription.html) for historical context.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#trivial-numeric-casts).
