# The `must_use` attribute: syntax, messages and use on types

r[attributes.diagnostics.must_use]

r[attributes.diagnostics.must_use.intro]
The *`must_use` [attribute](../attributes.md)* marks a value that should be used.

r[attributes.diagnostics.must_use.syntax]
The `must_use` attribute uses the [MetaWord](../meta-item-attribute-syntax.md) and [MetaNameValueStr](../meta-item-attribute-syntax.md) syntaxes.

> [!EXAMPLE]
> ```rust
> #[must_use]
> fn use_me1() -> u8 { 0 }
>
> #[must_use = "explanation of why it should be used"]
> fn use_me2() -> u8 { 0 }
> ```

r[attributes.diagnostics.must_use.allowed-positions]
The `must_use` attribute may be applied to a:

- [Struct](../../items/structs.md)
- [Enumeration](../../items/enumerations/enum-syntax-and-constructors.md)
- [Union](../../items/unions/unions.md)
- [Function](../../items/functions/functions.md)
- [Trait](../../items/traits/traits.md)

> [!NOTE]
> `rustc` ignores use in other positions but lints against it. This may become an error in the future.

r[attributes.diagnostics.must_use.duplicates]
The `must_use` attribute may be used only once on an item.

> [!NOTE]
> `rustc` lints against any use following the first. This may become an error in the future.

r[attributes.diagnostics.must_use.message]
The `must_use` attribute may include a message by using the [MetaNameValueStr](../meta-item-attribute-syntax.md) syntax, e.g., `#[must_use = "example message"]`. The message may be emitted as part of the lint.

r[attributes.diagnostics.must_use.type]
When the attribute is applied to a [struct](../../items/structs.md), [enumeration](../../items/enumerations/enum-syntax-and-constructors.md), or [union](../../items/unions/unions.md), if the [expression](../../statements-and-expressions/expressions/expressions.md) of an [expression statement](../../statements-and-expressions/statements/expression-statements.md#expression-statements) has that type, the use triggers the `unused_must_use` lint.

```rust,compile_fail
#![deny(unused_must_use)]
#[must_use]
struct MustUse();
MustUse(); // ERROR: Unused value that must be used.
```

r[attributes.diagnostics.must_use.type-uninhabited]
As an exception to attributes.diagnostics.must_use.type, the lint does not fire for `Result<(), E>` when `E` is [uninhabited](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md) or for `ControlFlow<B, ()>` when `B` is [uninhabited](../../appendices/glossary/values-size-alignment-arrays-and-initialization.md). A `#[non_exhaustive]` type from an external crate is not considered uninhabited for this purpose, because it may gain constructors in the future.

```rust
#![deny(unused_must_use)]
# use core::ops::ControlFlow;
fn f1() -> Result<(), !> { Ok(()) }
f1(); // OK: `!` is uninhabited.
fn f2() -> ControlFlow<!, ()> { ControlFlow::Continue(()) }
f2(); // OK: `!` is uninhabited.
```

r[attributes.diagnostics.must_use.fn]
If the [expression](../../statements-and-expressions/expressions/expressions.md) of an [expression statement](../../statements-and-expressions/statements/expression-statements.md#expression-statements) is a [call expression](../../statements-and-expressions/expressions/call-expressions.md) or [method call expression](../../statements-and-expressions/expressions/method-call-expressions.md) whose function operand is a function to which the attribute is applied, the use triggers the `unused_must_use` lint.

```rust,compile_fail
#![deny(unused_must_use)]
#[must_use]
fn f() {}
f(); // ERROR: Unused return value that must be used.
```

Source: [`diagnostics`](https://doc.rust-lang.org/1.100.1/reference/attributes/diagnostics.html#the-must_use-attribute).
