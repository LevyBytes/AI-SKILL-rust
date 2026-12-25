# `std::sync::atomic::fence`: atomic to fence, fence to atomic and fence to fence synchronization

## Atomic - Fence

An atomic operation on one thread will synchronize with a fence on another thread when:

-   on thread 1:
    -   an atomic operation 'X' with (at least) [`Release`](ordering-enum.md) ordering semantics on some atomic
        object 'm',

-   is paired on thread 2 with:
    -   an atomic read 'Y' with any order on 'm',
    -   followed by a fence 'B' with (at least) [`Acquire`](ordering-enum.md) ordering semantics.

This provides a happens-before dependence between X and B.

```text
    Thread 1                                          Thread 2

m.store(3, Release); X ---------
                               |
                               |
                               -------------> Y  if m.load(Relaxed) == 3 {
                                              B      fence(Acquire);
                                                     ...
                                                 }
```

## Fence - Atomic

A fence on one thread will synchronize with an atomic operation on another thread when:

-   on thread:
    -   a fence 'A' with (at least) [`Release`](ordering-enum.md) ordering semantics,
    -   followed by an atomic write 'X' with any ordering on some atomic object 'm',

-   is paired on thread 2 with:
    -   an atomic operation 'Y' with (at least) [`Acquire`](ordering-enum.md) ordering semantics.

This provides a happens-before dependence between A and Y.

```text
    Thread 1                                          Thread 2

fence(Release);      A
m.store(3, Relaxed); X ---------
                               |
                               |
                               -------------> Y  if m.load(Acquire) == 3 {
                                                     ...
                                                 }
```

## Fence - Fence

A fence on one thread will synchronize with a fence on another thread when:

-   on thread 1:
    -   a fence 'A' which has (at least) [`Release`](ordering-enum.md) ordering semantics,
    -   followed by an atomic write 'X' with any ordering on some atomic object 'm',

-   is paired on thread 2 with:
    -   an atomic read 'Y' with any ordering on 'm',
    -   followed by a fence 'B' with (at least) [`Acquire`](ordering-enum.md) ordering semantics.

This provides a happens-before dependence between A and B.

```text
    Thread 1                                          Thread 2

fence(Release);      A --------------
m.store(3, Relaxed); X ---------    |
                               |    |
                               |    |
                               -------------> Y  if m.load(Relaxed) == 3 {
                                    |-------> B      fence(Acquire);
                                                     ...
                                                 }
```

## Mandatory Atomic

Note that in the examples above, it is crucial that the access to `m` are atomic. Fences cannot
be used to establish synchronization between non-atomic accesses in different threads. However,
thanks to the happens-before relationship, any non-atomic access that happen-before the atomic
operation or fence with (at least) [`Release`](ordering-enum.md) ordering semantics are now also properly
synchronized with any non-atomic accesses that happen-after the atomic operation or fence with
(at least) [`Acquire`](ordering-enum.md) ordering semantics.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4814).
