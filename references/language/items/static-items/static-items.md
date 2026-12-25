# Static items, and using statics or consts

## Static items

r[items.static]

r[items.static.syntax]

```grammar,items
StaticItem ->
    ItemSafety?[^extern-safety] `static` `mut`? IDENTIFIER `:` Type ( `=` Expression )? `;`
```

r[items.static.intro]
A *static item* is similar to a [constant](../constant-items/constant-items.md), except that it represents an allocation in the program that is initialized with the initializer expression. All references and raw pointers to the static refer to the same allocation.

r[items.static.lifetime]
Static items have the `static` lifetime, which outlives all other lifetimes in a Rust program. Static items do not call [`drop`](../../type-system/destructors/destructors.md) at the end of the program.

r[items.static.storage-disjointness]
If the `static` has a size of at least 1 byte, this allocation is disjoint from all other such `static` allocations as well as heap allocations and stack-allocated variables. However, the storage of immutable `static` items can overlap with allocations that do not themselves have a unique address, such as [promoteds](../../type-system/destructors/temporary-lifetime-extension-and-promotion.md#constant-promotion) and [`const` items](../constant-items/constant-items.md).

r[items.static.namespace]
The static declaration defines a static value in the [value namespace](../../names/namespaces.md) of the module or block where it is located.

r[items.static.init]
The static initializer is a [constant expression](../../constant-evaluation/constant-expressions.md#constant-expressions) evaluated at compile time. Static initializers may refer to and read from other statics. When reading from mutable statics, they read the initial value of that static.

r[items.static.read-only]
Non-`mut` static items that contain a type that is not [interior mutable](../../type-system/interior-mutability.md) may be placed in read-only memory.

r[items.static.safety]
All access to a static is safe, but there are a number of restrictions on statics:

r[items.static.sync]

* The type must have the [`Sync`](../../../core/marker/sync-trait.md) trait bound to allow thread-safe access.

r[items.static.init-omission]
The initializer expression must be omitted in an [external block](../external-blocks/external-blocks.md), and must be provided for free static items.

r[items.static.safety-qualifiers]
The `safe` and `unsafe` qualifiers are semantically only allowed when used in an [external block](../external-blocks/external-blocks.md).

## Using statics or consts

r[items.static.alternate]

It can be confusing whether or not you should use a constant item or a static item. Constants should, in general, be preferred over statics unless one of the following are true:

* Large amounts of data are being stored.
* The single-address property of statics is required.
* Interior mutability is required.

[^extern-safety]: The `safe` and `unsafe` function qualifiers are only allowed semantically within `extern` blocks.

Source: [`static-items`](https://doc.rust-lang.org/1.100.1/reference/items/static-items.html).
