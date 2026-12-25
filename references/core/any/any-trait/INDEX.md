# `std::any::Any` trait, with the methods of `dyn Any`

- Open when a value of unknown type is held as `dyn Any`, or its runtime type is compared. [`std::any::Any` trait and its `type_id` method](any-trait-and-type-id.md).
- Open when only a yes or no is needed about what a type-erased value holds, also behind `Send` and `Sync`. [`dyn Any`: testing the type with `is`](is.md).
- Open when a shared reference to the concrete type inside a type-erased value is needed, also behind `Send` and `Sync`. [`dyn Any`: `downcast_ref`](downcast-ref.md).
- Open when the concrete value inside a type-erased one must be changed in place, also behind `Send` and `Sync`. [`dyn Any`: `downcast_mut`](downcast-mut.md).
- Open when the concrete type is already certain, only reading is needed and the check should be skipped. [`dyn Any`: `downcast_unchecked_ref`](downcast-unchecked-ref.md).
- Open when the concrete type is already certain, writing is needed and the check should be skipped. [`dyn Any`: `downcast_unchecked_mut`](downcast-unchecked-mut.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
