# `unnameable_types` lint (allowed by default)

The `unnameable_types` lint detects types for which you can get objects of that type,
but cannot name the type itself.

## Example

```rust,compile_fail
# #![allow(unused)]
#![deny(unnameable_types)]
mod m {
    pub struct S;
}

pub fn get_unnameable() -> m::S { m::S }
# fn main() {}
```

This will produce:

```text
error: struct `S` is reachable but cannot be named
 --> lint_example.rs:4:5
  |
4 |     pub struct S;
  |     ^^^^^^^^^^^^ reachable at visibility `pub`, but can only be named at visibility `pub(crate)`
  |
note: the lint level is defined here
 --> lint_example.rs:2:9
  |
2 | #![deny(unnameable_types)]
  |         ^^^^^^^^^^^^^^^^
```

## Explanation

It is often expected that if you can obtain an object of type `T`, then
you can name the type `T` as well; this lint attempts to enforce this rule.
The recommended action is to either reexport the type properly to make it nameable,
or document that users are not supposed to be able to name it for one reason or another.

Besides types, this lint applies to traits because traits can also leak through signatures,
and you may obtain objects of their `dyn Trait` or `impl Trait` types.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#unnameable-types).
