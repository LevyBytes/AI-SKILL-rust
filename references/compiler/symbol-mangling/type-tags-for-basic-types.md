# Type: the kinds of type, and the letters of the basic types

> type → \
>       *basic-type* \
>    | *[array-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[slice-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[tuple-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[splatted-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[ref-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[mut-ref-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[const-ptr-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[mut-ptr-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[fn-type](type-arrays-tuples-references-pointers-and-functions.md)* \
>    | *[dyn-trait-type](type-trait-objects-pattern-types-and-named-types.md)* \
>    | *[pattern-type](type-trait-objects-pattern-types-and-named-types.md)* \
>    | *[path](path-productions.md)* \
>    | *[backref](backref.md)*

A *type* represents a Rust [type](../../language/type-system/types/types.md).
The initial character can be used to distinguish which type is encoded.
The type encodings based on the initial tag character are:

* A *basic-type* is encoded as a single character:
  * `a` - `i8`
  * `b` - `bool`
  * `c` - `char`
  * `d` - `f64`
  * `e` - `str`
  * `f` - `f32`
  * `h` - `u8`
  * `i` - `isize`
  * `j` - `usize`
  * `l` - `i32`
  * `m` - `u32`
  * `n` - `i128`
  * `o` - `u128`
  * `s` - `i16`
  * `t` - `u16`
  * `u` - unit `()`
  * `v` - variadic `...`
  * `x` - `i64`
  * `y` - `u64`
  * `z` - `!`
  * `p` - [placeholder](const-generic-values.md#placeholders) `_`

Remaining primitives are encoded as a crate production, e.g. `C4f128`.

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#type).
