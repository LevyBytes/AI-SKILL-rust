# Generic parameters: order, defaults and attributes

## Generic parameters

r[items.generics]

r[items.generics.syntax]

```grammar,items
GenericParams -> `<` ( GenericParam (`,` GenericParam)* `,`? )? `>`

GenericParam -> OuterAttribute* ( LifetimeParam | TypeParam | ConstParam )

LifetimeParam -> Lifetime ( `:` LifetimeBounds? )?

TypeParam -> IDENTIFIER ( `:` Bounds? )? ( `=` Type )?

ConstParam ->
    `const` IDENTIFIER `:` Type
    ( `=` ( BlockExpression | IDENTIFIER | `-`?LiteralExpression ) )?
```

r[items.generics.intro]
[Functions](../functions/functions.md), [type aliases](../type-aliases.md), [structs](../structs.md), [enumerations](../enumerations/enum-syntax-and-constructors.md), [unions](../unions/unions.md), [traits](../traits/traits.md), and [implementations](../implementations/implementations.md) may be *parameterized* by types, constants, and lifetimes. These parameters are listed in angle brackets (`<...>`), usually immediately after the name of the item and before its definition. For implementations, which don't have a name, they come directly after `impl`.

r[items.generics.decl-order]
The order of generic parameters is restricted to lifetime parameters and then type and const parameters intermixed.

r[items.generics.duplicate-params]
The same parameter name may not be declared more than once in a GenericParams list.

Some examples of items with type, const, and lifetime parameters:

```rust
fn foo<'a, T>() {}
trait A<U> {}
struct Ref<'a, T> where T: 'a { r: &'a T }
struct InnerArray<T, const N: usize>([T; N]);
struct EitherOrderWorks<const N: bool, U>(U);
```

r[items.generics.scope]
Generic parameters are in scope within the item definition where they are declared. They are not in scope for items declared within the body of a function as described in [item declarations](../../statements-and-expressions/statements/item-and-let-declaration-statements.md#item-declarations). See [generic parameter scopes](../../names/scopes/generic-parameter-scopes-and-shadowing.md#generic-parameter-scopes) for more details.

r[items.generics.builtin-generic-types]
[References](../../type-system/types/pointer-types.md#shared-references-), [raw pointers](../../type-system/types/pointer-types.md#raw-pointers-const-and-mut), [arrays](../../type-system/types/array-types.md), [slices](../../type-system/types/slice-types.md), [tuples](../../type-system/types/tuple-types.md), and [function pointers](../../type-system/types/function-pointer-types.md) have lifetime or type parameters as well, but are not referred to with path syntax.

r[items.generics.invalid-lifetimes]
`'_` and `'static` are not valid lifetime parameter names.

## Attributes

r[items.generics.attributes]

Generic lifetime and type parameters allow [attributes](../../attributes/attributes.md) on them. There are no built-in attributes that do anything in this position, although custom derive attributes may give meaning to it.

This example shows using a custom derive attribute to modify the meaning of a generic parameter.

```rust,ignore
// Assume that the derive for MyFlexibleClone declared `my_flexible_clone` as
// an attribute it understands.
#[derive(MyFlexibleClone)]
struct Foo<#[my_flexible_clone(unbounded)] H> {
    a: *const H
}
```

Source: [`generics`](https://doc.rust-lang.org/1.100.1/reference/items/generics.html).
