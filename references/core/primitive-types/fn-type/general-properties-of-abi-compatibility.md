# Primitive type `fn`: general properties of ABI compatibility and types that lack it

Furthermore, ABI compatibility satisfies the following general properties:

- Every type is ABI-compatible with itself.
- If `T1` and `T2` are ABI-compatible and `T2` and `T3` are ABI-compatible, then so are `T1` and
  `T3` (i.e., ABI-compatibility is transitive).
- If `T1` and `T2` are ABI-compatible, then so are `T2` and `T1` (i.e., ABI-compatibility is
  symmetric).

More signatures can be ABI-compatible on specific targets, but that should not be relied upon
since it is not portable and not a stable guarantee.

Noteworthy cases of types *not* being ABI-compatible in general are:

* `bool` vs `u8`, `i32` vs `u32`, `char` vs `i32`: on some targets, the calling conventions for
  these types differ in terms of what they guarantee for the remaining bits in the register that
  are not used by the value.
* `i32` vs `f32` are not compatible either, as has already been mentioned above.
* `struct Foo(u32)` and `u32` are not compatible (without `repr(transparent)`) since structs are
  aggregate types and often passed in a different way than primitives like `i32`.

Note that these rules describe when two completely known types are ABI-compatible. When
considering ABI compatibility of a type declared in another crate (including the standard
library), consider that any type that has a private field or the `#[non_exhaustive]` attribute
may change its layout as a non-breaking update unless documented otherwise -- so for instance,
even if such a type is a 1-ZST or `repr(transparent)` right now, this might change with any
library version bump.

If the declared signature and the signature of the function pointer are ABI-compatible, then the
function call behaves as if every argument was [`transmute`d](../../intrinsics/transmute/transmute-function.md) from the
type in the function pointer to the type at the function declaration, and the return value is
[`transmute`d](../../intrinsics/transmute/transmute-function.md) from the type in the declaration to the type in the
pointer. All the usual caveats and concerns around transmutation apply; for instance, if the
function expects a `NonZero<i32>` and the function pointer uses the ABI-compatible type
`Option<NonZero<i32>>`, and the value used for the argument is `None`, then this call is Undefined
Behavior since transmuting `None::<NonZero<i32>>` to `NonZero<i32>` violates the non-zero
requirement.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1921).
