# Invalid values: primitive types, enums, structs and references

r[undefined.validity]

r[undefined.validity.def]
The Rust compiler assumes that all values produced during program execution are "valid", and producing an invalid value is hence immediate UB.

Whether a value is valid depends on the type:

r[undefined.validity.bool]

* A [`bool`](../type-system/types/boolean-type.md) value must be `false` (`0`) or `true` (`1`).

r[undefined.validity.fn-pointer]

* A `fn` pointer value must be non-null.

r[undefined.validity.char]

* A `char` value must not be a surrogate (i.e., must not be in the range `0xD800..=0xDFFF`) and must be equal to or less than `char::MAX`.

r[undefined.validity.never]

* A `!` value must never exist.

r[undefined.validity.scalar]

* An integer (`i*`/`u*`), floating point value (`f*`), or raw pointer must be initialized, i.e., must not be obtained from uninitialized memory.

r[undefined.validity.str]

* A `str` value is treated like `[u8]`, i.e. it must be initialized.

r[undefined.validity.enum]

* An `enum` must have a valid discriminant, and all fields of the variant indicated by that discriminant must be valid at their respective type.

r[undefined.validity.struct]

* A `struct`, tuple, and array requires all fields/elements to be valid at their respective type.

r[undefined.validity.union]

* For a `union`, the exact validity requirements are not decided yet. Obviously, all values that can be created entirely in safe code are valid. If the union has a [zero-sized](../appendices/glossary/values-size-alignment-arrays-and-initialization.md) field, then every possible value is valid. Further details are [still being debated](https://github.com/rust-lang/unsafe-code-guidelines/issues/438).

r[undefined.validity.reference-box]

* A reference or [`Box<T>`](../../alloc/boxed/box-struct/box-struct.md) must be aligned and non-null, it cannot be [dangling](misaligned-and-dangling-pointers.md#dangling-pointers), and it must point to a valid value (in case of dynamically sized types, using the actual dynamic type of the pointee as determined by the [metadata](../type-system/dynamically-sized-types.md)). Note that the last point (about pointing to a valid value) remains a subject of some debate.

Source: [`behavior-considered-undefined`](https://doc.rust-lang.org/1.100.1/reference/behavior-considered-undefined.html#invalid-values).
