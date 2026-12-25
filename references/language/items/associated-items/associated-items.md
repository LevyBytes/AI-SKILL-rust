# Associated items: declarations in traits and definitions in implementations

r[items.associated]

r[items.associated.syntax]

```grammar,items
AssociatedItem ->
    OuterAttribute* (
        MacroInvocationSemi
      | ( Visibility? ( TypeAlias | ConstantItem | Function ) )
    )
```

r[items.associated.intro]
*Associated Items* are the items declared in [traits](../traits/traits.md) or defined in [implementations](../implementations/implementations.md). They are called this because they are defined on an associate type - the type in the implementation.

r[items.associated.kinds]
They are a subset of the kinds of items you can declare in a module. Specifically, there are [associated functions](associated-functions-and-methods.md#associated-functions-and-methods) (including methods), [associated types](associated-type-declarations-and-definitions.md), and [associated constants](associated-constants.md#associated-constants).

r[items.associated.related]
Associated items are useful when the associated item is logically related to the associating item. For example, the `is_some` method on `Option` is intrinsically related to Options, so should be associated.

r[items.associated.decl-def]
Every associated item kind comes in two varieties: definitions that contain the actual implementation and declarations that declare signatures for definitions.

r[items.associated.trait-items]
It is the declarations that make up the contract of traits and what is available on generic types.

Source: [`associated-items`](https://doc.rust-lang.org/1.100.1/reference/items/associated-items.html).
