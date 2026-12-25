# `useless_deprecated` lint (deny by default)

The `useless_deprecated` lint detects deprecation attributes with no effect.

## Example

```rust,compile_fail
struct X;

#[deprecated = "message"]
impl Default for X {
    fn default() -> Self {
        X
    }
}
```

This will produce:

```text
error: the `deprecated` attribute cannot be used on trait impl blocks
 --> lint_example.rs:4:3
  |
4 | #[deprecated = "message"]
  |   ^^^^^^^^^^
  |
  = help: the `deprecated` attribute can be applied to associated consts, associated types, constants, crates, data types, enum variants, foreign statics, functions, inherent impl blocks, macro defs, modules, statics, struct fields, traits, type aliases, and use statements
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: `#[deny(useless_deprecated)]` on by default
```

## Explanation

Deprecation attributes have no effect on trait implementations.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#useless-deprecated).
