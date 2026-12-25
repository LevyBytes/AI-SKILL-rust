# `#[repr(C)]` Enums With Fields

r[layout.repr.c.adt]

r[layout.repr.c.adt.intro]
The representation of a `repr(C)` enum with fields is a `repr(C)` struct with two fields, also called a "tagged union" in C:

r[layout.repr.c.adt.tag]

- a `repr(C)` version of the enum with all fields removed ("the tag")

r[layout.repr.c.adt.fields]

- a `repr(C)` union of `repr(C)` structs for the fields of each variant that had them ("the payload")

> [!NOTE]
> Due to the representation of `repr(C)` structs and unions, if a variant has a single field there is no difference between putting that field directly in the union or wrapping it in a struct; any system which wishes to manipulate such an `enum`'s representation may therefore use whichever form is more convenient or consistent for them.

The full example is in [repr-c-enums-with-fields-example.rs](../../../../assets/language/repr-c-enums-with-fields-example.rs), 46 lines.

Source: [`type-layout`](https://doc.rust-lang.org/1.100.1/reference/type-layout.html#reprc-enums-with-fields).
