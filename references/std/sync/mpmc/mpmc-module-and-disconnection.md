# `std::sync::mpmc` module: channel kinds and disconnection

Module `std::sync::mpmc`.

Nightly-only: `mpmc_channel`.

Multi-producer, multi-consumer FIFO queue communication primitives.

This module provides message-based communication over channels, concretely
defined by two types:

* [`Sender`](sender-struct/sender-struct.md)
* [`Receiver`](receiver-struct/receiver-struct.md)

[`Sender`](sender-struct/sender-struct.md)s are used to send data to a set of [`Receiver`](receiver-struct/receiver-struct.md)s where each item
sent is delivered to (at most) one receiver. Both sender and receiver are
cloneable (multi-producer) such that many threads can send simultaneously
to receivers (multi-consumer).

These channels come in two flavors:

1. An asynchronous, infinitely buffered channel. The [`channel`](channel-function.md) function
   will return a `(Sender, Receiver)` tuple where all sends will be
   **asynchronous** (they never block for space to become available; see
   [`std::sync`](../blocking-guarantees.md#blocking-guarantees) for precise guarantees on blocking.) The channel
   conceptually has an infinite buffer.

2. A synchronous, bounded channel. The [`sync_channel`](sync-channel-function.md) function will
   return a `(Sender, Receiver)` tuple where the storage for pending
   messages is a pre-allocated buffer of a fixed size. All sends will be
   **synchronous** by blocking until there is buffer space available. Note
   that a bound of 0 is allowed, causing the channel to become a "rendezvous"
   channel where each sender atomically hands off a message to a receiver.

## Disconnection

The send and receive operations on channels will all return a [`Result`](../../../core/result/result-enum/result-enum.md)
indicating whether the operation succeeded or not. An unsuccessful operation
is normally indicative of the other half of a channel having "hung up" by
being dropped in its corresponding thread.

Once half of a channel has been deallocated, most operations can no longer
continue to make progress, so [`Err`](../../../core/result/result-enum/result-enum.md) will be returned. Many applications
will continue to [`unwrap`](../../../core/result/result-enum/unwrap.md) the results returned from this module,
instigating a propagation of failure among threads if one unexpectedly dies.

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs).
