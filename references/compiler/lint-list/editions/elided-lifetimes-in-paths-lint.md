# `elided_lifetimes_in_paths` lint (allowed by default)

The `elided_lifetimes_in_paths` lint detects the use of hidden
lifetime parameters.

## Example

```rust,compile_fail
#![deny(elided_lifetimes_in_paths)]
#![deny(warnings)]
struct Foo<'a> {
    x: &'a u32
}

fn foo(x: &Foo) {
}
```

This will produce:

```text
error: hidden lifetime parameters in types are deprecated
 --> lint_example.rs:8:12
  |
8 | fn foo(x: &Foo) {
  |            ^^^ expected lifetime parameter
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(elided_lifetimes_in_paths)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^
help: indicate the anonymous lifetime
  |
8 | fn foo(x: &Foo<'_>) {
  |               ++++
```

## Explanation

Elided lifetime parameters can make it difficult to see at a glance
that borrowing is occurring. This lint ensures that lifetime
parameters are always explicitly stated, even if it is the `'_`
[placeholder lifetime](../../../language/type-system/lifetime-elision/lifetime-elision-in-functions.md#lifetime-elision-in-functions).

This lint is "allow" by default because it has some known issues, and
may require a significant transition for old code.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#elided-lifetimes-in-paths).
