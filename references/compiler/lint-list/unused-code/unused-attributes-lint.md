# `unused_attributes` lint (warn by default)

The `unused_attributes` lint detects attributes that were not used by
the compiler.

## Example

```rust
#![ignore]
```

This will produce:

```text
warning: the `ignore` attribute cannot be used on crates
 --> lint_example.rs:1:4
  |
1 | #![ignore]
  |    ^^^^^^
  |
  = help: the `ignore` attribute can only be applied to functions
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: `#[warn(unused_attributes)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

Unused [attributes](../../../language/attributes/attributes.md) may indicate the attribute is placed in the wrong
position. Consider removing it, or placing it in the correct position.
Also consider if you intended to use an _inner attribute_ (with a `!`
such as `#![allow(unused)]`) which applies to the item the attribute
is within, or an _outer attribute_ (without a `!` such as
`#[allow(unused)]`) which applies to the item *following* the
attribute.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-attributes).
