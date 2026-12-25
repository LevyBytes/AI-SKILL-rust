# `std::mem::type_info` module: compile-time reflection

- Open when reflection hands out a value that stands for one field of a struct, tuple or enum variant. [`std::mem::type_info::FieldId` struct](field-id-struct.md).
- Open when reflection code asks what a field is called, what it holds or where it sits in its container. [`FieldId`: `type_id`, `name` and `offset`](field-id-type-id-name-and-offset.md).
- Open when compile-time reflection starts from a generic type parameter with `Type::of`. [`std::mem::type_info` module and its `Type` struct](type-info-module-and-type.md).
- Open when reflection has found that a type implements a trait and its vtable is wanted. [`std::mem::type_info::TraitImpl` struct](trait-impl-struct.md).
- Open when reflection matches on whether a type is a tuple, array, struct, integer or another kind. [`std::mem::type_info::TypeKind` enum](type-kind-enum.md).
- Open when reflection on a `dyn` type must list its traits, their type IDs or auto traits. [`std::mem::type_info`: `DynTrait`, `DynTraitPredicate` and `Trait`](trait-object-info.md).
- Open when reflection reads the lifetimes, types and const values a struct, enum or union was instantiated with. [`std::mem::type_info`: `Generic`, `Lifetime`, `GenericType` and `Const`](generic-argument-info.md).
- Open when reflection meets the string slice type. [`std::mem::type_info::Str` struct](str-struct.md).
- Open when reflection reads the arguments, return type, safety or ABI of a function pointer type. [`std::mem::type_info::FnPtr` struct](fn-ptr-struct.md).
- Open when reflection asks which calling convention a function pointer uses. [`std::mem::type_info::Abi` enum](abi-enum.md).
- Open when reflection asks for the name of an enum variant or whether it is non-exhaustive. [`std::mem::type_info::VariantId` struct](variant-id-struct.md).
- Open when a `TypeId` is needed for a type that does not outlive `'static`. [`std::mem::type_info::of` function](of-function.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
