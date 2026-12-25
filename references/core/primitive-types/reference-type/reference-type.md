# Primitive type `reference`: borrowing, lifetimes and comparison

Primitive type `reference`.

Stable since 1.0.0.

References, `&T` and `&mut T`.

A reference represents a borrow of some owned value. You can get one by using the `&` or `&mut`
operators on a value, or by using a [`ref`](../../../std/keywords/ref-keyword.md) or
[`ref mut`](../../../std/keywords/ref-keyword.md) pattern.

For those familiar with pointers, a reference is just a pointer that is assumed to be
aligned, not null, and pointing to memory containing a valid value of `T` - for example,
[`&bool`](../bool-type/bool-type.md) can only point to an allocation containing the integer values `1`
([`true`](../../../std/keywords/true-and-false.md)) or `0` ([`false`](../../../std/keywords/true-and-false.md)), but
creating a [`&bool`](../bool-type/bool-type.md) that points to an allocation containing
the value `3` causes undefined behavior.
In fact, [`Option<&T>`](../../option/option-enum/option-enum.md) has the same memory representation as a
nullable but aligned pointer, and can be passed across FFI boundaries as such.

In most cases, references can be used much like the original value. Field access, method
calling, and indexing work the same (save for mutability rules, of course). In addition, the
comparison operators transparently defer to the referent's implementation, allowing references
to be compared the same as owned values.

References have a lifetime attached to them, which represents the scope for which the borrow is
valid. A lifetime is said to "outlive" another one if its representative scope is as long or
longer than the other. The `'static` lifetime is the longest lifetime, which represents the
total life of the program. For example, string literals have a `'static` lifetime because the
text data is embedded into the binary of the program, rather than in an allocation that needs
to be dynamically managed.

`&mut T` references can be freely coerced into `&T` references with the same referent type, and
references with longer lifetimes can be freely coerced into references with shorter ones.

[`PartialEq`](../../cmp/partial-eq-trait/partial-eq-trait.md) will compare referenced values. It is possible to compare the reference address
using reference-pointer coercion and raw pointer equality via [`ptr::eq`](../../ptr/eq-and-addr-eq.md#eq).

```rust
use std::ptr;

let five = 5;
let other_five = 5;
let five_ref = &five;
let same_five_ref = &five;
let other_five_ref = &other_five;

assert!(five_ref == same_five_ref);
assert!(five_ref == other_five_ref);

assert!(ptr::eq(five_ref, same_five_ref));
assert!(!ptr::eq(five_ref, other_five_ref));
```

For more information on how to use references, see [the book's section on "References and
Borrowing"](../../../book/understanding-ownership/borrowing-a-string-with-a-reference.md).

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1646).
