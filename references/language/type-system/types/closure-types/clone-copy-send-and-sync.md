# Other traits of closures: `Clone`, `Copy`, `Send` and `Sync`

r[type.closure.traits]

r[type.closure.traits.intro]
All closure types implement [`Sized`](../../../special-types-and-traits/send-sync-auto-traits-and-sized.md#sized). Additionally, closure types implement the following traits if allowed to do so by the types of the captures it stores:

* [`Clone`](../../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#clone)
* [`Copy`](../../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#copy)
* [`Sync`](../../../special-types-and-traits/send-sync-auto-traits-and-sized.md#sync)
* [`Send`](../../../special-types-and-traits/send-sync-auto-traits-and-sized.md#send)

r[type.closure.traits.behavior]
The rules for [`Send`](../../../special-types-and-traits/send-sync-auto-traits-and-sized.md#send) and [`Sync`](../../../special-types-and-traits/send-sync-auto-traits-and-sized.md#sync) match those for normal struct types, while [`Clone`](../../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#clone) and [`Copy`](../../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#copy) behave as if [derived](../../../attributes/the-derive-attribute.md). For [`Clone`](../../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#clone), the order of cloning of the captured values is left unspecified.

Because captures are often by reference, the following general rules arise:

* A closure is [`Sync`](../../../special-types-and-traits/send-sync-auto-traits-and-sized.md#sync) if all captured values are [`Sync`](../../../special-types-and-traits/send-sync-auto-traits-and-sized.md#sync).
* A closure is [`Send`](../../../special-types-and-traits/send-sync-auto-traits-and-sized.md#send) if all values captured by non-unique immutable reference are [`Sync`](../../../special-types-and-traits/send-sync-auto-traits-and-sized.md#sync), and all values captured by unique immutable or mutable reference, copy, or move are [`Send`](../../../special-types-and-traits/send-sync-auto-traits-and-sized.md#send).
* A closure is [`Clone`](../../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#clone) or [`Copy`](../../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#copy) if it does not capture any values by unique immutable or mutable reference, and if all values it captures by copy or move are [`Clone`](../../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#clone) or [`Copy`](../../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#copy), respectively.

Source: [`closure`](https://doc.rust-lang.org/1.100.1/reference/types/closure.html#other-traits).
