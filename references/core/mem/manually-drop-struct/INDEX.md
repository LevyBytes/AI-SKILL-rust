# `std::mem::ManuallyDrop` struct and its methods

- Open when a value's destructor should not run by itself, or a wrapped value that was already dropped must stay out of safe APIs. [`std::mem::ManuallyDrop` struct](manually-drop-struct.md).
- Open when one field must be dropped after the others and reordering the declarations may be enough. [`ManuallyDrop`: controlling the drop order of fields](drop-order.md).
- Open when deriving `Debug`, `Clone` or comparison traits on a public type whose field may already have been dropped. [`ManuallyDrop`: hazards when it is a field of a struct or enum](safety-hazards-in-structs-and-enums.md).
- Open when code supports older compilers and moves the wrapper after its contents were dropped. [`ManuallyDrop`: undefined behavior with `Box` before Rust 1.96](pre-1-96-interaction-with-box.md).
- Open when wrapping a value whose destructor will be called by hand or never. [`ManuallyDrop`: `new`](new.md).
- Open when the wrapped value should get its normal destructor back, or must be moved out inside a `drop` method. [`ManuallyDrop`: taking the value out with `into_inner` and `take`](into-inner-and-take.md).
- Open when the destructor of the wrapped value must run exactly once and the value must not be used again. [`ManuallyDrop`: `drop`](drop.md).
- Open when a bound or conversion depends on which traits `ManuallyDrop` implements. [Traits implemented by `ManuallyDrop`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
