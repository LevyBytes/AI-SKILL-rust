# `stable_features` lint (warn by default)

The `stable_features` lint detects a [`feature` attribute](../../../unstable-features/the-unstable-book.md) that
has since been made stable.

## Example

```rust
#![feature(test_accepted_feature)]
fn main() {}
```

This will produce:

```text
warning: the feature `test_accepted_feature` has been stable since 1.0.0 and no longer requires an attribute to enable
 --> lint_example.rs:1:12
  |
1 | #![feature(test_accepted_feature)]
  |            ^^^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(stable_features)]` on by default
```

## Explanation

When a feature is stabilized, it is no longer necessary to include a
`#![feature]` attribute for it. To fix, simply remove the
`#![feature]` attribute.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#stable-features).
