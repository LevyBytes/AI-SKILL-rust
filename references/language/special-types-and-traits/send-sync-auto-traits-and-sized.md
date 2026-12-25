# `Send`, `Sync`, the other auto traits and `Sized`

## `Send`

r[lang-types.send]

The [`Send`](../../core/marker/send-trait.md) trait indicates that a value of this type is safe to send from one thread to another.

## `Sync`

r[lang-types.sync]

r[lang-types.sync.intro]
The [`Sync`](../../core/marker/sync-trait.md) trait indicates that a value of this type is safe to share between multiple threads.

r[lang-types.sync.static-constraint]
This trait must be implemented for all types used in immutable [`static` items](../items/static-items/static-items.md).

## Auto traits

r[lang-types.auto-traits]

r[lang-types.auto-traits.intro]
The [`Send`](../../core/marker/send-trait.md), [`Sync`](../../core/marker/sync-trait.md), [`Unpin`](../../core/marker/unpin-trait.md), [`UnwindSafe`](../../core/panic/unwind-safe-and-ref-unwind-safe.md), and [`RefUnwindSafe`](../../core/panic/unwind-safe-and-ref-unwind-safe.md) traits are _auto traits_. Auto traits have special properties.

r[lang-types.auto-traits.auto-impl]
If no explicit implementation or negative implementation is written out for an auto trait for a given type, then the compiler implements it automatically according to the following rules:

r[lang-types.auto-traits.builtin-composite]

* `&T`, `&mut T`, `*const T`, `*mut T`, `[T; n]`, and `[T]` implement the trait if `T` does.

r[lang-types.auto-traits.fn-item-pointer]

* Function item types and function pointers automatically implement the trait.

r[lang-types.auto-traits.aggregate]

* Structs, enums, unions, and tuples implement the trait if all of their fields do.

r[lang-types.auto-traits.closure]

* Closures implement the trait if the types of all of their captures do. A closure that captures a `T` by shared reference and a `U` by value implements any auto traits that both `&T` and `U` do.

r[lang-types.auto-traits.generic-impl]
For generic types (counting the built-in types above as generic over `T`), if a generic implementation is available, then the compiler does not automatically implement it for types that could use the implementation except that they do not meet the requisite trait bounds. For instance, the standard library implements `Send` for all `&T` where `T` is `Sync`; this means that the compiler will not implement `Send` for `&T` if `T` is `Send` but not `Sync`.

r[lang-types.auto-traits.negative]
Auto traits can also have negative implementations, shown as `impl !AutoTrait for T` in the standard library documentation, that override the automatic implementations. For example `*mut T` has a negative implementation of `Send`, and so `*mut T` is not `Send`, even if `T` is. There is currently no stable way to specify additional negative implementations; they exist only in the standard library.

r[lang-types.auto-traits.trait-object-marker]
Auto traits may be added as an additional bound to any [trait object](../type-system/types/trait-objects.md), even though normally only one trait is allowed. For instance, `Box<dyn Debug + Send + UnwindSafe>` is a valid type.

## `Sized`

r[lang-types.sized]

r[lang-types.sized.intro]
The [`Sized`](../../core/marker/sized-meta-sized-and-pointee-sized-traits.md) trait indicates that the size of this type is known at compile-time; that is, it's not a [dynamically sized type](../type-system/dynamically-sized-types.md).

r[lang-types.sized.implicit-sized]
[Type parameters](../type-system/types/type-parameters.md) (except `Self` in traits) are `Sized` by default, as are [associated types](../items/associated-items/associated-type-declarations-and-definitions.md).

r[lang-types.sized.implicit-impl]
`Sized` is always implemented automatically by the compiler, not by [implementation items](../items/implementations/implementations.md).

r[lang-types.sized.relaxation]
These implicit `Sized` bounds may be relaxed by using the special `?Sized` bound.

Source: [`special-types-and-traits`](https://doc.rust-lang.org/1.100.1/reference/special-types-and-traits.html#send).
