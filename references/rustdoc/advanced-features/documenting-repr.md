# When `#[repr(...)]` is shown in the docs

## `#[repr(...)]`: Documenting the representation of a type

Generally, rustdoc only displays the representation of a given type if none of its variants are
`#[doc(hidden)]` and if all of its fields are public and not `#[doc(hidden)]` since it's likely
not meant to be considered part of the public ABI otherwise.

Note that there's no way to overwrite that heuristic and force rustdoc to show the representation
regardless.

### `#[repr(transparent)]`

You can read more about `#[repr(transparent)]` itself in the [Rust Reference](../../language/type-system/type-layout/the-transparent-representation.md#the-transparent-representation) and
in the [Rustonomicon](../../unsafe-rust/data-layout/repr-transparent.md#reprtransparent).

Since this representation is only considered part of the public ABI if the single field with non-trivial
size or alignment is public and if the documentation does not state otherwise, rustdoc helpfully displays
the attribute if and only if the non-1-ZST field is public and not `#[doc(hidden)]` or
– in case all fields are 1-ZST fields - at least one field is public and not `#[doc(hidden)]`.
The term *1-ZST* refers to types that are one-aligned and zero-sized.

It would seem that one can manually hide the attribute with `#[cfg_attr(not(doc), repr(transparent))]`
if one wishes to declare the representation as private even if the non-1-ZST field is public.
However, due to [current limitations](https://github.com/rust-lang/rust/issues/114952), this method is not always guaranteed to work.
Therefore, if you would like to do so, you should always write that down in prose independently of whether
you use `cfg_attr` or not.

Source: [`advanced-features`](https://doc.rust-lang.org/1.100.1/rustdoc/advanced-features.html#repr-documenting-the-representation-of-a-type).
