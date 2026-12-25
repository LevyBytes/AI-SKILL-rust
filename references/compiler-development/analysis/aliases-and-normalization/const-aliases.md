# Const aliases

Unlike type aliases, const aliases are not represented directly in the type system.
Instead, const aliases are always an anonymous body containing a path expression to a const item.
This means that the only "const alias" in the type system is an anonymous unevaluated const body.

As such there is no `ConstKind::Alias(AliasCtKind::Projection/Inherent/Free, _)`.
Instead, we only have `ConstKind::Unevaluated`, which is used for representing anonymous constants.

```rust
fn foo<const N: usize>() {}

const FREE_CONST: usize = 1 + 1;

fn bar() {
    foo::<{ FREE_CONST }>();
    // The const arg is represented with some anonymous constant:
    // ```pseudo-rust
    // const ANON: usize = FREE_CONST;
    // foo::<ConstKind::Unevaluated(DefId(ANON), [])>();
    // ```
}
```

This is likely to change as const generics functionality is improved.
For example, `feature(associated_const_equality)` and `feature(gca_min_const_items)` both require handling const aliases similarly to types (without an anonymous constant wrapping all const args).

Source: [`normalization`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/normalization.md#const-aliases).
