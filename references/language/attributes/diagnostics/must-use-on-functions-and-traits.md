# `must_use` on functions and traits

r[attributes.diagnostics.must_use.trait]
If the [expression](../../statements-and-expressions/expressions/expressions.md) of an [expression statement](../../statements-and-expressions/statements/expression-statements.md#expression-statements) is a [call expression](../../statements-and-expressions/expressions/call-expressions.md) or [method call expression](../../statements-and-expressions/expressions/method-call-expressions.md) whose function operand is a function that returns an [impl trait](../../type-system/types/impl-trait-type/syntax-and-limitations.md) or a [dyn trait](../../type-system/types/trait-objects.md) type where one or more traits in the bound are marked with the attribute, the use triggers the `unused_must_use` lint.

```rust,compile_fail
#![deny(unused_must_use)]
#[must_use]
trait Tr {}
impl Tr for () {}
fn f() -> impl Tr {}
f(); // ERROR: Unused implementor that must be used.
```

r[attributes.diagnostics.must_use.trait-function]
When the attribute is applied to a function in a trait declaration, the rules described in [attributes.diagnostics.must_use.fn](must-use-syntax-messages-and-types.md) also apply when the function operand of the [call expression](../../statements-and-expressions/expressions/call-expressions.md) or [method call expression](../../statements-and-expressions/expressions/method-call-expressions.md) is an implementation of that function.

```rust,compile_fail
#![deny(unused_must_use)]
trait Tr {
    #[must_use]
    fn use_me(&self);
}

impl Tr for () {
    fn use_me(&self) {}
}

().use_me(); // ERROR: Unused return value that must be used.
```

```rust,compile_fail
# #![deny(unused_must_use)]
# trait Tr {
#     #[must_use]
#     fn use_me(&self);
# }
#
# impl Tr for () {
#     fn use_me(&self) {}
# }
#
<() as Tr>::use_me(&());
//          ^^^^^^^^^^^ ERROR: Unused return value that must be used.
```

r[attributes.diagnostics.must_use.block-expr]
When checking the [expression](../../statements-and-expressions/expressions/expressions.md) of an [expression statement](../../statements-and-expressions/statements/expression-statements.md#expression-statements) for [attributes.diagnostics.must_use.type](must-use-syntax-messages-and-types.md), [attributes.diagnostics.must_use.fn](must-use-syntax-messages-and-types.md), attributes.diagnostics.must_use.trait, and attributes.diagnostics.must_use.trait-function, the lint looks through [block expressions](../../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md) (including [`unsafe` blocks](../../statements-and-expressions/expressions/block-expressions/unsafe-blocks.md#unsafe-blocks) and [labeled block expressions](../../statements-and-expressions/expressions/block-expressions/block-evaluation-and-value.md#labeled-block-expressions)) to the trailing expression of each. This applies recursively for nested block expressions.

```rust,compile_fail
#![deny(unused_must_use)]
#[must_use]
fn f() {}

{ f() };        // ERROR: The lint looks through block expressions.
unsafe { f() }; // ERROR: The lint looks through `unsafe` blocks.
{ { f() } };    // ERROR: The lint looks through nested blocks.
```

r[attributes.diagnostics.must_use.trait-impl-function]
When used on a function in a trait implementation, the attribute does nothing.

```rust
#![deny(unused_must_use)]
trait Tr {
    fn f(&self);
}

impl Tr for () {
    #[must_use] // This has no effect.
    fn f(&self) {}
}

().f(); // OK.
```

Source: [`diagnostics`](https://doc.rust-lang.org/1.100.1/reference/attributes/diagnostics.html#the-must_use-attribute).
