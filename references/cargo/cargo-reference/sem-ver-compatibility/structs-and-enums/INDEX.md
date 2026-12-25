# SemVer: struct fields and enum variants

- Open when a struct that users build with a literal gets another field. [Major: adding a private or public field when all current fields are public](adding-a-field-when-all-are-public.md).
- Open when the internals of a struct change that already hides at least one field from its users. [Minor: adding or removing private fields when at least one already exists](private-fields-when-one-exists.md).
- Open when switching between positional and named fields in a type that hides them. [Minor: going from a tuple struct with all private fields (with at least one field) to a normal struct, or vice versa](tuple-struct-to-normal-struct.md).
- Open when an exhaustive `match` or a pattern in a user's crate would stop compiling after an enum grows. [Major: adding new enum variants without `non_exhaustive`, or new fields to a variant](new-enum-variants-and-variant-fields.md).
- Open when marking a published type `#[non_exhaustive]` to keep room for later additions. [Major: adding `non_exhaustive` to an existing enum, variant, or struct with no private fields](adding-non-exhaustive.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
