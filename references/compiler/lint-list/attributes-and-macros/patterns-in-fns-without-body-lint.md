# `patterns_in_fns_without_body` lint (deny by default)

The `patterns_in_fns_without_body` lint detects `mut` identifier
patterns as a parameter in functions without a body.

## Example

```rust,compile_fail
trait Trait {
    fn foo(mut arg: u8);
}
```

This will produce:

```text
error: patterns aren't allowed in functions without bodies
 --> lint_example.rs:3:12
  |
3 |     fn foo(mut arg: u8);
  |            ^^^^^^^ help: remove `mut` from the parameter: `arg`
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #35203 <https://github.com/rust-lang/rust/issues/35203>
  = note: `#[deny(patterns_in_fns_without_body)]` (part of `#[deny(future_incompatible)]`) on by default
```

## Explanation

To fix this, remove `mut` from the parameter in the trait definition;
it can be used in the implementation. That is, the following is OK:

```rust
trait Trait {
    fn foo(arg: u8); // Removed `mut` here
}

impl Trait for i32 {
    fn foo(mut arg: u8) { // `mut` here is OK

    }
}
```

Trait definitions can define functions without a body to specify a
function that implementors must define. The parameter names in the
body-less functions are only allowed to be `_` or an [identifier](../../../language/lexical-structure/identifiers.md) for
documentation purposes (only the type is relevant). Previous versions
of the compiler erroneously allowed [identifier patterns](../../../language/patterns/identifier-pattern-bindings-and-subpatterns.md) with the
`mut` keyword, but this was not intended to be allowed. This is a
[future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a hard error in the
future. See [issue #35203](https://github.com/rust-lang/rust/issues/35203) for more details.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#patterns-in-fns-without-body).
