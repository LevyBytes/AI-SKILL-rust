# Behavior considered undefined

r[undefined]

r[undefined.intro]
Rust code is incorrect if it exhibits any of the behaviors in the following list. This includes code within `unsafe` blocks and `unsafe` functions. `unsafe` only means that avoiding undefined behavior is on the programmer; it does not change anything about the fact that Rust programs must never cause undefined behavior.

r[undefined.soundness]
It is the programmer's responsibility when writing `unsafe` code to ensure that any safe code interacting with the `unsafe` code cannot trigger these behaviors. `unsafe` code that satisfies this property for any safe client is called *sound*; if `unsafe` code can be misused by safe code to exhibit undefined behavior, it is *unsound*.

> [!WARNING]
> The following list is not exhaustive; it may grow or shrink. There is no formal model of Rust's semantics for what is and is not allowed in unsafe code, so there may be more behavior considered unsafe. We also reserve the right to make some of the behavior in that list defined in the future. In other words, this list does not say that anything will *definitely* always be undefined in all future Rust versions (but we might make such commitments for some list items in the future).
>
> Please read the [Rustonomicon](../../unsafe-rust/the-rustonomicon.md) before writing unsafe code.

r[undefined.race]

* Data races.

r[undefined.pointer-access]

* Accessing (loading from or storing to) a place that is [dangling](misaligned-and-dangling-pointers.md#dangling-pointers) or [based on a misaligned pointer](misaligned-and-dangling-pointers.md#places-based-on-misaligned-pointers).

r[undefined.place-projection]

* Performing an offsetting place projection that violates the requirements of [in-bounds pointer arithmetic](../../core/primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#offset). An offsetting place projection is a [field expression](../statements-and-expressions/expressions/field-access-expressions.md), a [tuple index expression](../statements-and-expressions/expressions/tuple-and-tuple-indexing-expressions.md#tuple-indexing-expressions), or an [array/slice index expression](../statements-and-expressions/expressions/array-and-slice-indexing-expressions.md#array-and-slice-indexing-expressions).

r[undefined.alias]

* Breaking the pointer aliasing rules. The exact aliasing rules are not determined yet, but here is an outline of the general principles:

  * `&T` must point to memory that is not mutated while they are live (except for data inside an [`UnsafeCell<U>`](../../core/cell/unsafe-cell-struct/unsafe-cell-struct.md)).
  * `&mut T` must point to memory that is not read or written by any pointer not derived from the reference and that no other reference points to while they are live (with no exceptions).
  * `Box<T>` is treated similar to `&'static mut T` for the purpose of these rules.

  These rules apply to *all* references and `Box<T>`, including those stored inside private fields (e.g., if your type has a private field of type `&mut T`, that reference must be unique in the sense described above for as long as values of your type are live).

  The exact liveness duration is not specified, but some bounds exist:

  * For references, the liveness duration is upper-bounded by the syntactic lifetime assigned by the borrow checker; it cannot be live any *longer* than that lifetime.
  * Each time a reference or box is dereferenced or reborrowed, it is considered live.
  * Each time a reference or box is passed to or returned from a function, it is considered live.
  * When a reference (but not a `Box`!) is passed to a function, it is live at least as long as that function call, again except if the `&T` contains an [`UnsafeCell<U>`](../../core/cell/unsafe-cell-struct/unsafe-cell-struct.md).

  All this also applies when values of these types are passed in a (nested) field of a compound type, but not behind pointer indirections.

r[undefined.immutable]

* Mutating immutable bytes. All bytes reachable through a [const-promoted](../type-system/destructors/temporary-lifetime-extension-and-promotion.md#constant-promotion) expression are immutable, as well as bytes reachable through borrows in `static` and `const` initializers that have been [lifetime-extended](../type-system/destructors/temporary-lifetime-extension-and-promotion.md#temporary-lifetime-extension) to `'static`. The bytes owned by an immutable binding or immutable `static` are immutable, unless those bytes are part of an [`UnsafeCell<U>`](../../core/cell/unsafe-cell-struct/unsafe-cell-struct.md).

  Moreover, the bytes [pointed to](misaligned-and-dangling-pointers.md#pointed-to-bytes) by a shared reference, including transitively through other references (both shared and mutable) and `Box`es, are immutable; transitivity includes those references stored in fields of compound types.

  A mutation is any write of more than 0 bytes which overlaps with any of the relevant bytes (even if that write does not change the memory contents).

r[undefined.intrinsic]

* Invoking undefined behavior via compiler intrinsics.

r[undefined.target-feature]

* Executing code compiled with platform features that the current platform does not support (see [`target_feature`](../attributes/code-generation/target-features/the-target-feature-attribute.md#the-target_feature-attribute)), *except* if the platform explicitly documents this to be safe.

r[undefined.call]

* Calling a function with the wrong [call ABI](../items/external-blocks/standard-abi-strings.md), or unwinding past a stack frame that does not allow unwinding (e.g. by calling a `"C-unwind"` function imported or transmuted as a `"C"` function or function pointer).

r[undefined.invalid]

* Producing an [invalid value](invalid-values-by-type.md). "Producing" a value happens any time a value is assigned to or read from a place, passed to a function/primitive operation or returned from a function/primitive operation.

r[undefined.asm]

* Incorrect use of inline assembly. For more details, refer to the [rules](../inline-assembly/register-memory-and-stack-rules-for-asm.md) to follow when writing code that uses inline assembly.

r[undefined.runtime]

* Violating assumptions of the Rust runtime. Most assumptions of the Rust runtime are currently not explicitly documented.
  * For assumptions specifically related to unwinding, see the [panic documentation](../panic/unwinding-across-ffi-boundaries.md#unwinding-across-ffi-boundaries).
  * The runtime assumes that a Rust stack frame is not deallocated without executing destructors for local variables owned by the stack frame. This assumption can be violated by C functions like `longjmp`.

> [!NOTE]
> Undefined behavior affects the entire program. For example, calling a function in C that exhibits undefined behavior of C means your entire program contains undefined behaviour that can also affect the Rust code. And vice versa, undefined behavior in Rust can cause adverse affects on code executed by any FFI calls to other languages.

Source: [`behavior-considered-undefined`](https://doc.rust-lang.org/1.100.1/reference/behavior-considered-undefined.html).
