# `std::sync::atomic` module: what atomic types are and how to share them

Module `std::sync::atomic`, also `core::sync::atomic`.

Stable since 1.0.0.

Atomic types

Atomic types provide primitive shared-memory communication between
threads, and are the building blocks of other concurrent
types.

This module defines atomic versions of a select number of primitive
types, including [`AtomicBool`](atomic-bool-alias.md), [`AtomicIsize`](atomic-isize-and-atomic-usize.md), [`AtomicUsize`](atomic-isize-and-atomic-usize.md),
[`AtomicI8`](atomic-i8-and-atomic-u8.md), [`AtomicU16`](atomic-i16-and-atomic-u16.md), etc.
Atomic types present operations that, when used correctly, synchronize
updates between threads.

Atomic variables are safe to share between threads (they implement [`Sync`](../../marker/sync-trait.md))
but they do not themselves provide the mechanism for sharing and follow the
[threading model](../../../std/thread/the-threading-model.md#the-threading-model) of Rust.
The most common way to share an atomic variable is to put it into an [`Arc`](../../../alloc/sync/arc-struct/arc-struct.md) (an
atomically-reference-counted shared pointer).

Atomic types may be stored in static variables, initialized using
the constant initializers like [`AtomicBool::new`](atomic-struct/atomic-bool/new-and-into-inner.md#new). Atomic statics
are often used for lazy global initialization.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
