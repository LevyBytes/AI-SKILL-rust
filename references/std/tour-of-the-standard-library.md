# `std` crate: tour of containers, collections, platform abstractions and I/O

## A Tour of The Rust Standard Library

The rest of this crate documentation is dedicated to pointing out notable
features of The Rust Standard Library.

### Containers and collections

The [`option`](../core/option/option-module.md) and [`result`](../core/result/result-module.md) modules define optional and error-handling
types, [`Option<T>`](../core/option/option-enum/option-enum.md) and [`Result<T, E>`](../core/result/result-enum/result-enum.md). The [`iter`](../core/iter/iter-module-and-organization.md) module defines
Rust's iterator trait, [`Iterator`](../core/iter/iterator-trait/iterator-trait-and-item.md), which works with the [`for`](../book/common-programming-concepts/control-flow/looping-over-a-collection-by-index.md) loop to
access collections.

The standard library exposes three common ways to deal with contiguous
regions of memory:

* [`Vec<T>`](../alloc/vec/vec-struct/vec-struct.md) - A heap-allocated *vector* that is resizable at runtime.
* [`[T; N]`](../core/primitive-types/array-type/array-type.md) - An inline *array* with a fixed size at compile time.
* [`[T]`](../core/primitive-types/slice-type/slice-type.md) - A dynamically sized *slice* into any other kind of contiguous
  storage, whether heap-allocated or not.

Slices can only be handled through some kind of *pointer*, and as such come
in many flavors such as:

* `&[T]` - *shared slice*
* `&mut [T]` - *mutable slice*
* [`Box<[T]>`](../alloc/boxed/boxed-module.md) - *owned slice*

[`str`](../core/primitive-types/str-type/str-type.md), a UTF-8 string slice, is a primitive type, and the standard library
defines many methods for it. Rust [`str`](../core/primitive-types/str-type/str-type.md)s are typically accessed as
immutable references: `&str`. Use the owned [`String`](../alloc/string/string-struct/string-struct.md) for building and
mutating strings.

For converting to strings use the [`format!`](../alloc/format-macro.md) macro, and for converting from
strings use the [`FromStr`](../core/str/from-str-trait.md) trait.

Data may be shared by placing it in a reference-counted box or the [`Rc`](../alloc/rc/rc-struct/rc-struct.md)
type, and if further contained in a [`Cell`](../core/cell/cell-struct/cell-struct.md) or [`RefCell`](../core/cell/ref-cell-struct/ref-cell-struct.md), may be mutated
as well as shared. Likewise, in a concurrent setting it is common to pair an
atomically-reference-counted box, [`Arc`](../alloc/sync/arc-struct/arc-struct.md), with a [`Mutex`](sync/poison/mutex-struct/mutex-struct-and-examples.md) to get the same
effect.

The [`collections`](collections/choosing-a-collection.md) module defines maps, sets, linked lists and other
typical collection types, including the common [`HashMap<K, V>`](collections/hash-map/hash-map-struct/hash-map-struct.md).

### Platform abstractions and I/O

Besides basic data types, the standard library is largely concerned with
abstracting over differences in common platforms, most notably Windows and
Unix derivatives.

Common types of I/O, including [files](fs/file-struct/file-struct.md), [TCP](net/tcp-stream-struct/tcp-stream-struct.md), and [UDP](net/udp-socket-struct/udp-socket-struct.md), are defined in
the [`io`](io/readers-and-writers.md), [`fs`](fs/fs-module.md), and [`net`](net/net-module.md) modules.

The [`thread`](thread/the-threading-model.md) module contains Rust's threading abstractions. [`sync`](sync/the-need-for-synchronization.md)
contains further primitive shared memory types, including [`atomic`](../core/sync/atomic/atomic-module.md), [`mpmc`](sync/mpmc/mpmc-module-and-disconnection.md) and
[`mpsc`](sync/mpsc/mpsc-module-and-disconnection.md), which contains the channel types for message passing.

Source: [`std`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/lib.rs).
