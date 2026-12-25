# `std::pin`: self-referential structs and intrusive linked lists

## Examples of address-sensitive types

### A self-referential struct

Self-referential structs are the simplest kind of address-sensitive type.

It is often useful for a struct to hold a pointer back into itself, which
allows the program to efficiently track subsections of the struct.
Below, the `slice` field is a pointer into the `data` field, which
we could imagine being used to track a sliding window of `data` in parser
code.

As mentioned before, this pattern is also used extensively by compiler-generated
[`Future`](../future/future-trait.md)s.

The full example is in [examples-of-address-sensitive-types-example.rs](../../../assets/core/examples-of-address-sensitive-types-example.rs), 62 lines.

### An intrusive, doubly-linked list

In an intrusive doubly-linked list, the collection itself does not own the memory in which
each of its elements is stored. Instead, each client is free to allocate space for elements it
adds to the list in whichever manner it likes, including on the stack! Elements can be stored
in a stack frame shorter-lived than the collection, provided they are removed from the list
before that frame goes out of scope.

To make such an intrusive data structure work, every element stores pointers to its predecessor
and successor within its own data, rather than having the list structure itself managing those
pointers. It is in this sense that the structure is "intrusive": the details of how an
element is stored within the larger structure "intrudes" on the implementation of the element
type itself!

The full implementation details of such a data structure are outside the scope of this
documentation, but we will discuss how [`Pin`](pin-struct/pin-struct.md) can help to do so.

Using such an intrusive pattern, elements may only be added when they are pinned. If we think
about the consequences of adding non-pinned values to such a list, this becomes clear:

*Moving* or otherwise invalidating an element's data would invalidate the pointers back to it
which are stored in the elements ahead and behind it. Thus, in order to soundly dereference
the pointers stored to the next and previous elements, we must satisfy the guarantee that
nothing has invalidated those pointers (which point to data that we do not own).

Moreover, the [`Drop`](../ops/drop-trait/drop-trait.md) implementation of each element must in some way notify its
predecessor and successor elements that it should be removed from the list before it is fully
destroyed, otherwise the pointers back to it would again become invalidated.

Crucially, this means we have to be able to rely on [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop) always being called before an
element is invalidated. If an element could be deallocated or otherwise invalidated without
calling [`drop`](../ops/drop-trait/drop-method-and-explicit-calls.md#drop), the pointers to it stored in its neighboring elements would
become invalid, which would break the data structure.

Therefore, pinning data also comes with [the "`Drop` guarantee"](the-drop-guarantee.md#subtle-details-and-the-drop-guarantee).

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs).
