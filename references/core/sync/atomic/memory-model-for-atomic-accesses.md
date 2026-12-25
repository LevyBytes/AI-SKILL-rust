# `std::sync::atomic`: Memory model for atomic accesses

## Memory model for atomic accesses

Rust atomics currently follow the same rules as [C++20 atomics](https://en.cppreference.com/w/cpp/atomic), specifically the rules
from the [`intro.races`](https://timsong-cpp.github.io/cppwp/n4868/intro.multithread#intro.races) section, without the "consume" memory ordering. Since
C++ uses an object-based memory model whereas Rust is access-based, a bit of translation work
has to be done to apply the C++ rules to Rust: whenever C++ talks about "the value of an
object", we understand that to mean the resulting bytes obtained when doing a read. When the C++
standard talks about "the value of an atomic object", this refers to the result of doing an
atomic load (via the operations provided in this module). A "modification of an atomic object"
refers to an atomic store.

The end result is *almost* equivalent to saying that creating a *shared reference* to one of the
Rust atomic types corresponds to creating an `atomic_ref` in C++, with the `atomic_ref` being
destroyed when the lifetime of the shared reference ends. The main difference is that Rust
permits concurrent atomic and non-atomic reads to the same memory as those cause no issue in the
C++ memory model, they are just forbidden in C++ because memory is partitioned into "atomic
objects" and "non-atomic objects" (with `atomic_ref` temporarily converting a non-atomic object
into an atomic object).

The most important aspect of this model is that *data races* are undefined behavior. A data race
is defined as conflicting non-synchronized accesses where at least one of the accesses is
non-atomic. Here, accesses are *conflicting* if they affect overlapping regions of memory and at
least one of them is a write. (A `compare_exchange` or `compare_exchange_weak` that does not
succeed is not considered a write.) They are *non-synchronized* if neither of them
*happens-before* the other, according to the happens-before order of the memory model.

The other possible cause of undefined behavior in the memory model are mixed-size accesses: Rust
inherits the C++ limitation that non-synchronized conflicting atomic accesses may not partially
overlap. In other words, every pair of non-synchronized atomic accesses must be either disjoint,
access the exact same memory (including using the same access size), or both be reads.

Each atomic access takes an [`Ordering`](ordering-enum.md) which defines how the operation interacts with the
happens-before order. These orderings behave the same as the corresponding [C++20 atomic
orderings](https://en.cppreference.com/w/cpp/atomic/memory_order). For more information, see the [nomicon](../../../unsafe-rust/concurrency/atomics.md).

The full example is in [memory-model-for-atomic-accesses-example.rs](../../../../assets/core/memory-model-for-atomic-accesses-example.rs), 47 lines. It is marked `no_run,undefined_behavior` upstream.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
