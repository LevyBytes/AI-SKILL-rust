# Major: changing the alignment, layout, or size of a well-defined type

It is a breaking change to change the alignment, layout, or size of a type that was previously well-defined.

In general, types that use the [the default representation](../../../../language/type-system/type-layout/the-rust-representation.md) do not have a well-defined alignment, layout, or size.
The compiler is free to alter the alignment, layout, or size, so code should not make any assumptions about it.

> [!NOTE]
> It may be possible for external crates to break if they make assumptions about the alignment, layout, or size of a type even if it is not well-defined.
> This is not considered a SemVer breaking change since those assumptions should not be made.

Some examples of changes that are not a breaking change are (assuming no other rules in this guide are violated):

* Adding, removing, reordering, or changing fields of a default representation struct, union, or enum in such a way that the change follows the other rules in this guide (for example, using `non_exhaustive` to allow those changes, or changes to private fields that are already private).
  See [struct-add-private-field-when-public](../structs-and-enums/adding-a-field-when-all-are-public.md), [struct-add-public-field-when-no-private](../structs-and-enums/adding-a-field-when-all-are-public.md), [struct-private-fields-with-private](../structs-and-enums/private-fields-when-one-exists.md), [enum-fields-new](../structs-and-enums/new-enum-variants-and-variant-fields.md).
* Adding variants to a default representation enum, if the enum uses `non_exhaustive`.
  This may change the alignment or size of the enumeration, but those are not well-defined.
  See [enum-variant-new](../structs-and-enums/new-enum-variants-and-variant-fields.md).
* Adding, removing, reordering, or changing private fields of a `repr(C)` struct, union, or enum, following the other rules in this guide (for example, using `non_exhaustive`, or adding private fields when other private fields already exist).
  See [repr-c-private-change](extending-repr-c-types.md).
* Adding variants to a `repr(C)` enum, if the enum uses `non_exhaustive`.
  See [repr-c-enum-variant-new](extending-repr-c-types.md).
* Adding `repr(C)` to a default representation struct, union, or enum.
  See [repr-c-add](adding-and-removing-repr-c.md).
* Adding `repr(<int>)` [primitive representation](../../../../language/type-system/type-layout/primitive-representations-of-enums.md) to an enum.
  See [repr-int-enum-add](adding-and-removing-repr-int.md).
* Adding `repr(transparent)` to a default representation struct or enum.
  See [repr-transparent-add](adding-and-removing-repr-transparent.md).

Types that use the [`repr` attribute](../../../../language/type-system/type-layout/representations.md) can be said to have an alignment and layout that is defined in some way that code may make some assumptions about that may break as a result of changing that type.

In some cases, types with a `repr` attribute may not have an alignment, layout, or size that is well-defined.
In these cases, it may be safe to make changes to the types, though care should be exercised.
For example, types with private fields that do not otherwise document their alignment, layout, or size guarantees cannot be relied upon by external crates since the public API does not fully define the alignment, layout, or size of the type.

A common example where a type with *private* fields is well-defined is a type with a single private field with a generic type, using `repr(transparent)`,
and the prose of the documentation discusses that it is transparent to the generic type.
For example, see [`UnsafeCell`](../../../../core/cell/unsafe-cell-struct/memory-layout.md#memory-layout).

Some examples of breaking changes are:

* Adding `repr(packed)` to a struct or union.
  See [repr-packed-add](adding-or-changing-repr-packed.md).
* Adding `repr(align)` to a struct, union, or enum.
  See [repr-align-add](adding-and-removing-repr-align.md).
* Removing `repr(packed)` from a struct or union.
  See [repr-packed-remove](removing-repr-packed.md).
* Changing the value N of `repr(packed(N))` if that changes the alignment or layout.
  See [repr-packed-n-change](adding-or-changing-repr-packed.md).
* Changing the value N of `repr(align(N))` if that changes the alignment.
  See [repr-align-n-change](changing-the-value-of-repr-align.md).
* Removing `repr(align)` from a struct, union, or enum.
  See [repr-align-remove](adding-and-removing-repr-align.md).
* Changing the order of public fields of a `repr(C)` type.
  See [repr-c-shuffle](order-of-public-repr-c-fields.md).
* Removing `repr(C)` from a struct, union, or enum.
  See [repr-c-remove](adding-and-removing-repr-c.md).
* Removing `repr(<int>)` from an enum.
  See [repr-int-enum-remove](adding-and-removing-repr-int.md).
* Changing the primitive representation of a `repr(<int>)` enum.
  See [repr-int-enum-change](changing-repr-int.md).
* Removing `repr(transparent)` from a struct or enum.
  See [repr-transparent-remove](adding-and-removing-repr-transparent.md).

Source: [`semver`](https://doc.rust-lang.org/1.100.1/cargo/reference/semver.html#type-layout).
