# Special types: `Box<T>`, `Rc<T>`, `Arc<T>`, `Pin<P>`, `UnsafeCell<T>`, `PhantomData<T>` and `VaList<'_>`

## Special types and traits

r[lang-types]

r[lang-types.intro]
Certain types and traits that exist in [the standard library](../../std/std-crate-and-what-its-documentation-contains.md) are known to the Rust compiler. This chapter documents the special features of these types and traits.

## `Box<T>`

r[lang-types.box]

r[lang-types.box.intro]
[`Box<T>`](../../alloc/boxed/box-struct/box-struct.md) has a few special features that Rust doesn't currently allow for user defined types.

r[lang-types.box.deref]

* The [dereference operator](../statements-and-expressions/expressions/operator-expressions/the-dereference-operator.md) for `Box<T>` produces a place which can be [moved from](../statements-and-expressions/expressions/moved-and-copied-types.md). This means that the `*` operator and the destructor of `Box<T>` are built-in to the language.

r[lang-types.box.receiver]

* [Methods](../items/associated-items/associated-functions-and-methods.md#associated-functions-and-methods) can take `Box<Self>` as a receiver.

r[lang-types.box.fundamental]

* A trait may be implemented for `Box<T>` in the same crate as `T`, which the [orphan rules](../items/implementations/trait-implementations-and-the-orphan-rule.md#trait-implementation-coherence) prevent for other generic types.

## `Rc<T>`

r[lang-types.rc]

r[lang-types.rc.receiver]
[Methods](../items/associated-items/associated-functions-and-methods.md#associated-functions-and-methods) can take [`Rc<Self>`](../../alloc/rc/rc-struct/rc-struct.md) as a receiver.

## `Arc<T>`

r[lang-types.arc]

r[lang-types.arc.receiver]
[Methods](../items/associated-items/associated-functions-and-methods.md#associated-functions-and-methods) can take [`Arc<Self>`](../../alloc/sync/arc-struct/arc-struct.md) as a receiver.

## `Pin<P>`

r[lang-types.pin]

r[lang-types.pin.receiver]
[Methods](../items/associated-items/associated-functions-and-methods.md#associated-functions-and-methods) can take [`Pin<P>`](../../core/pin/pin-struct/pin-struct.md) as a receiver.

## `UnsafeCell<T>`

r[lang-types.unsafe-cell]

r[lang-types.unsafe-cell.interior-mut]
[`std::cell::UnsafeCell<T>`](../../core/cell/unsafe-cell-struct/unsafe-cell-struct.md) is used for [interior mutability](../type-system/interior-mutability.md). It ensures that the compiler doesn't perform optimisations that are incorrect for such types.

r[lang-types.unsafe-cell.read-only-alloc]
It also ensures that [`static` items](../items/static-items/static-items.md) which have a type with interior mutability aren't placed in memory marked as read only.

## `PhantomData<T>`

r[lang-types.phantom-data]

[`std::marker::PhantomData<T>`](../../core/marker/phantom-data-struct/phantom-data-struct-and-layout.md) is a [zero-sized](../appendices/glossary/values-size-alignment-arrays-and-initialization.md), minimum alignment, type that is considered to own a `T` for the purposes of [variance](../type-system/variance.md), [drop check](../../unsafe-rust/ownership/drop-check/drop-order-and-the-outlives-relationship.md), and [auto traits](send-sync-auto-traits-and-sized.md#auto-traits).

## `VaList<'_>`

r[lang-types.va-list]

[`VaList`](../../core/ffi/va-list-struct/va-list-struct.md) is used for [C-variadic functions](../items/functions/c-variadic-parameter-list.md).

> [!NOTE]
> [`VaList`](../../core/ffi/va-list-struct/va-list-struct.md) is ABI compatible with the C `va_list` type; see [items.fn.c-variadic.abi-compatibility](../items/functions/c-variadic-desugaring-and-va-list.md).

Source: [`special-types-and-traits`](https://doc.rust-lang.org/1.100.1/reference/special-types-and-traits.html).
