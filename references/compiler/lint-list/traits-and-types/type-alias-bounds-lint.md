# `type_alias_bounds` lint (warn by default)

The `type_alias_bounds` lint detects bounds in type aliases.

## Example

```rust
type SendVec<T: Send> = Vec<T>;
```

This will produce:

```text
warning: bounds on generic parameters in type aliases are not enforced
 --> lint_example.rs:2:17
  |
2 | type SendVec<T: Send> = Vec<T>;
  |                 ^^^^ will not be checked at usage sites of the type alias
  |
  = note: this is a known limitation of the type checker that may be lifted in a future edition.
          see issue #112792 <https://github.com/rust-lang/rust/issues/112792> for more information
  = help: add `#![feature(checked_type_aliases)]` to the crate attributes to enable the desired semantics
  = note: `#[warn(type_alias_bounds)]` on by default
help: remove this bound
  |
2 - type SendVec<T: Send> = Vec<T>;
2 + type SendVec<T> = Vec<T>;
  |
```

## Explanation

Trait and lifetime bounds on generic parameters and in where clauses of
type aliases are not checked at usage sites of the type alias. Moreover,
they are not thoroughly checked for correctness at their definition site
either similar to the aliased type.

This is a known limitation of the type checker that may be lifted in a
future edition. Permitting such bounds in light of this was unintentional.

While these bounds may have secondary effects such as enabling the use of
"shorthand" associated type paths[^1] and affecting the default trait
object lifetime[^2] of trait object types passed to the type alias, this
should not have been allowed until the aforementioned restrictions of the
type checker have been lifted.

Using such bounds is highly discouraged as they are actively misleading.

[^1]: https://doc.rust-lang.org/core/index.html#how-to-use-the-core-library [^1]: I.e., paths of the form `T::Assoc` where `T` is a type parameter bounded by trait `Trait` which defines an associated type called `Assoc` as opposed to a fully qualified path of the form `<T as Trait>::Assoc`.
[^2]: <https://doc.rust-lang.org/reference/lifetime-elision.html#default-trait-object-lifetimes>

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#type-alias-bounds).
