# Boolean type: size, values and bit validity

## Boolean type

r[type.bool]

r[type.bool.intro]

```rust
let b: bool = true;
```

The *boolean type* or *bool* is a primitive data type that can take on one of two values, called *true* and *false*.

r[type.bool.literal]
Values of this type may be created using a [literal expression](../../statements-and-expressions/expressions/literal-expressions/literal-and-boolean-literal-expressions.md) using the keywords `true` and `false` corresponding to the value of the same name.

r[type.bool.namespace]
This type is a part of the [language prelude](../../names/preludes/language-macro-use-and-tool-preludes.md#language-prelude) with the [name](../../names/names-and-explicitly-declared-entities.md) `bool`.

r[type.bool.layout]
An object with the boolean type has a [size and alignment](../type-layout/size-and-alignment.md#size-and-alignment) of 1 each.

r[type.bool.repr]
The value false has the bit pattern `0x00` and the value true has the bit pattern `0x01`. It is [undefined behavior](../../unsafety/behavior-considered-undefined.md) for an object with the boolean type to have any other bit pattern.

r[type.bool.use]
The boolean type is the type of many operands in various [expressions](../../statements-and-expressions/expressions/expressions.md):

r[type.bool.use-in-condition]

* The condition operand in [if expressions](../../statements-and-expressions/expressions/if-expressions/if-conditions-and-branches.md) and [while expressions](../../statements-and-expressions/expressions/loop-expressions/predicate-loops-and-condition-chains.md#predicate-loops)

r[type.bool.use-in-lazy-operator]

* The operands in [lazy boolean operator expressions](../../statements-and-expressions/expressions/operator-expressions/lazy-boolean-operators.md#lazy-boolean-operators)

> [!NOTE]
> The boolean type acts similarly to but is not an [enumerated type](enumerated-types.md). In practice, this mostly means that constructors are not associated to the type (e.g. `bool::true`).

r[type.bool.traits]
Like all primitives, the boolean type [implements](../../items/implementations/implementations.md) the [traits](../../items/traits/traits.md) [`Clone`](../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#clone), [`Copy`](../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#copy), [`Sized`](../../special-types-and-traits/send-sync-auto-traits-and-sized.md#sized), [`Send`](../../special-types-and-traits/send-sync-auto-traits-and-sized.md#send), and [`Sync`](../../special-types-and-traits/send-sync-auto-traits-and-sized.md#sync).

> [!NOTE]
> See the [standard library docs](../../../core/primitive-types/bool-type/bool-type.md) for library operations.

## Bit validity

r[type.bool.validity]

The single byte of a `bool` is guaranteed to be initialized (in other words, `transmute::<bool, u8>(...)` is always sound -- but since some bit patterns are invalid `bool`s, the inverse is not always sound).

Source: [`boolean`](https://doc.rust-lang.org/1.100.1/reference/types/boolean.html).
