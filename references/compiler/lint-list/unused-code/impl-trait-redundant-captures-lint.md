# `impl_trait_redundant_captures` lint (allowed by default)

The `impl_trait_redundant_captures` lint warns against cases where use of the
precise capturing `use<...>` syntax is not needed.

In the 2024 edition, `impl Trait`s will capture all lifetimes in scope.
If precise-capturing `use<...>` syntax is used, and the set of parameters
that are captures are *equal* to the set of parameters in scope, then
the syntax is redundant, and can be removed.

## Example

```rust,edition2024,compile_fail
# #![deny(impl_trait_redundant_captures)]
fn test<'a>(x: &'a i32) -> impl Sized + use<'a> { x }
```

This will produce:

```text
error: all possible in-scope parameters are already captured, so `use<...>` syntax is redundant
 --> lint_example.rs:3:28
  |
3 | fn test<'a>(x: &'a i32) -> impl Sized + use<'a> { x }
  |                            ^^^^^^^^^^----------
  |                                      |
  |                                      help: remove the `use<...>` syntax
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(impl_trait_redundant_captures)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

To fix this, remove the `use<'a>`, since the lifetime is already captured
since it is in scope.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#impl-trait-redundant-captures).
