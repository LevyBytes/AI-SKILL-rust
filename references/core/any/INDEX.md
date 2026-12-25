# `std::any` module: `Any`, `TypeId` and type names

- Open when learning what dynamic typing can do, or `type_id()` on a `Box<dyn Any>` gives the type of the box. [`std::any` module: `dyn Any`, `TypeId` and smart pointers](any-module.md).
- Open when a type-erased value is tested for its type or cast back to it. [`std::any::Any` trait, with the methods of `dyn Any`](any-trait/INDEX.md).
- Open when a diagnostic should print the type of a generic parameter or of a value. [`std::any::type_name` and `type_name_of_val`](type-name-and-type-name-of-val.md).
- Open when types are compared by identifier, or inspected by reflection at compile time. [`std::any::TypeId` struct, with its methods](type-id-struct/INDEX.md).
- Open when a bound is missing for a non-static conversion to `dyn Trait` with `try_as_dyn`. [`std::any::TryAsDynCompatible` trait](try-asdyn-compatible-trait.md).
- Open when generic code should use a trait if `T` happens to implement it, and the call may fail to compile. [`std::any::try_as_dyn` and `try_as_dyn_mut`](try-as-dyn-and-try-as-dyn-mut.md).
- Open when a lifetime-dependent or builtin impl is not found by the call. [`try_as_dyn`: why it returns `None` for a type that implements the trait](try-as-dyn-examples-of-false-negatives.md).
- Open when a generic function should print through `Debug` where it exists, or compare bytewise for certain types. [`try_as_dyn`: examples](try-as-dyn-examples.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
