# Attribute `allow`

The `allow` attribute suppresses lint diagnostics that would otherwise produce
warnings or errors. It can be used on any lint or lint group (except those
set to [`forbid`](forbid-attribute.md)).

```rust
#[allow(dead_code)]
fn unused_function() {
    // ...
}

fn main() {
  // `unused_function` does not generate a compiler warning.
}
```

Without `#[allow(dead_code)]`, the example above would emit:

```text
warning: function `unused_function` is never used
 --> main.rs:1:4
  |
1 | fn unused_function() {
  |    ^^^^^^^^^^^^^^^
  |
  = note: `#[warn(dead_code)]` (part of `#[warn(unused)]`) on by default

  warning: 1 warning emitted
```

Multiple lints can be set to `allow` at once with commas:

```rust
#[allow(unused_variables, unused_mut)]
fn main() {
    let mut x: u32 = 42;
}
```

This is mostly used to prevent lint warnings or errors while still under development.

It cannot override a lint that has been set to [`forbid`](forbid-attribute.md).

It's also important to consider that overusing `allow` could make code harder to maintain
and possibly hide issues. To mitigate this issue, using the `expect` attribute is preferred.

`allow` can be overridden by [`warn`](warn-attribute.md), [`deny`](deny-attribute.md), and [`forbid`](forbid-attribute.md).

[Finding the supported lint checks and their default settings](deny-attribute.md).

For more information, see the Reference on [the `allow` attribute](../../language/attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes).

Source: [`attribute_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/attribute_docs.rs#L87).
