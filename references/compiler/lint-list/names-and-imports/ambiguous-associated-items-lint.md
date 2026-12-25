# `ambiguous_associated_items` lint (deny by default)

The `ambiguous_associated_items` lint detects ambiguity between
[associated items](../../../language/items/associated-items/associated-items.md) and [enum variants](../../../language/items/enumerations/enum-syntax-and-constructors.md).

## Example

```rust,compile_fail
enum E {
    V
}

trait Tr {
    type V;
    fn foo() -> Self::V;
}

impl Tr for E {
    type V = u8;
    // `Self::V` is ambiguous because it may refer to the associated type or
    // the enum variant.
    fn foo() -> Self::V { 0 }
}
```

This will produce:

```text
error: ambiguous associated item
  --> lint_example.rs:15:17
   |
15 |     fn foo() -> Self::V { 0 }
   |                 ^^^^^^^
   |
note: `V` could refer to the variant defined here
  --> lint_example.rs:3:5
   |
 3 |     V
   |     ^
note: `V` could also refer to the associated type defined here
  --> lint_example.rs:7:5
   |
 7 |     type V;
   |     ^^^^^^
   = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
   = note: for more information, see issue #57644 <https://github.com/rust-lang/rust/issues/57644>
   = note: `#[deny(ambiguous_associated_items)]` (part of `#[deny(future_incompatible)]`) on by default
help: use fully-qualified syntax
   |
15 -     fn foo() -> Self::V { 0 }
15 +     fn foo() -> <E as Tr>::V { 0 }
   |
```

## Explanation

Previous versions of Rust did not allow accessing enum variants
through [type aliases](../../../language/items/type-aliases.md#type-aliases). When this ability was added (see [RFC 2338](https://rust-lang.github.io/rfcs/2338-type-alias-enum-variants.html)), this
introduced some situations where it can be ambiguous what a type
was referring to.

To fix this ambiguity, you should use a [qualified path](../../../language/names/paths/qualified-paths.md) to explicitly
state which type to use. For example, in the above example the
function can be written as `fn f() -> <Self as Tr>::V { 0 }` to
specifically refer to the associated type.

This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints) lint to transition this to a hard
error in the future. See [issue #57644](https://github.com/rust-lang/rust/issues/57644) for more details.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#ambiguous-associated-items).
