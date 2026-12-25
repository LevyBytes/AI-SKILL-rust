# `meta_variable_misuse` lint (allowed by default)

The `meta_variable_misuse` lint detects possible meta-variable misuse
in macro definitions.

## Example

```rust,compile_fail
#![deny(meta_variable_misuse)]

macro_rules! foo {
    () => {};
    ($( $i:ident = $($j:ident),+ );*) => { $( $( $i = $k; )+ )* };
}

fn main() {
    foo!();
}
```

This will produce:

```text
error: unknown macro variable `k`
 --> lint_example.rs:5:55
  |
5 |     ($( $i:ident = $($j:ident),+ );*) => { $( $( $i = $k; )+ )* };
  |                                                       ^^
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(meta_variable_misuse)]
  |         ^^^^^^^^^^^^^^^^^^^^
```

## Explanation

There are quite a few different ways a [`macro_rules`](../../../language/macros/macros-and-macro-rules-syntax.md) macro can be
improperly defined. Many of these errors were previously only detected
when the macro was expanded or not at all. This lint is an attempt to
catch some of these problems when the macro is *defined*.

This lint is "allow" by default because it may have false positives
and other issues. See [issue #61053](https://github.com/rust-lang/rust/issues/61053) for more details.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#meta-variable-misuse).
