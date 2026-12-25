# Unsafety: the operations that need `unsafe`

r[safety]

r[safety.intro]
Unsafe operations are those that can potentially violate the memory-safety guarantees of Rust's static semantics.

r[safety.unsafe-ops]
The following language level features cannot be used in the safe subset of Rust:

r[safety.unsafe-deref]

- Dereferencing a [raw pointer](../type-system/types/pointer-types.md).

r[safety.unsafe-static]

- Reading or writing a [mutable](../items/static-items/mutable-statics.md) or unsafe [external](../items/external-blocks/external-blocks.md) static variable.

r[safety.unsafe-union-access]

- Accessing a field of a [`union`](../items/unions/unions.md), other than to assign to it.

r[safety.unsafe-call]

- Calling an unsafe function.

r[safety.unsafe-target-feature-call]

- Calling a safe function marked with a [`target_feature`](../attributes/code-generation/target-features/the-target-feature-attribute.md) from a function that does not have a `target_feature` attribute enabling the same features (see [attributes.codegen.target_feature.safety-restrictions](../attributes/code-generation/target-features/the-target-feature-attribute.md)).

r[safety.unsafe-impl]

- Implementing an [unsafe trait](../items/traits/traits.md#unsafe-traits).

r[safety.unsafe-extern]

- Declaring an [`extern`](../items/external-blocks/external-blocks.md) block[^extern-2024].

r[safety.unsafe-attribute]

- Applying an [unsafe attribute](../attributes/attributes.md) to an item.

[^extern-2024]: Prior to the 2024 edition, extern blocks were allowed to be declared without `unsafe`.

Source: [`unsafety`](https://doc.rust-lang.org/1.100.1/reference/unsafety.html).
