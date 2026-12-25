# `Vec`: guarantees about layout, allocation and capacity

## Guarantees

The following section is to be read as an addendum of the
[memory layout](../vec-module.md#memory-layout) section.

Due to its incredibly fundamental nature, `Vec` makes a lot of guarantees
about its design. This ensures that it's as low-overhead as possible in
the general case, and can be correctly manipulated in primitive ways
by unsafe code.

A vector containing the elements `'a'` and `'b'` with capacity 4 can be
visualized as below. The top part is the `Vec` struct, it contains a
pointer to the head of the allocation in the heap, length and capacity.
The bottom part is the allocation on the heap, a contiguous memory block.

```text
            ptr      len  capacity
       +--------+--------+--------+
       | 0x0123 |      2 |      4 |
       +--------+--------+--------+
            |
            v
Heap   +--------+--------+--------+--------+
       |    'a' |    'b' | uninit | uninit |
       +--------+--------+--------+--------+
```

- **uninit** represents memory that is not initialized, see [`MaybeUninit`](../../../core/mem/maybe-uninit-union/maybe-uninit-union.md).
- Note: the ABI is not stable and `Vec` makes no guarantees about its memory
  layout (including the order of fields).

`Vec` will never perform a "small optimization" where elements are actually
stored on the stack for two reasons:

* It would make it more difficult for unsafe code to correctly manipulate
  a `Vec`. The contents of a `Vec` wouldn't have a stable address if it were
  only moved, and it would be more difficult to determine if a `Vec` had
  actually allocated memory.

* It would penalize the general case, incurring an additional branch
  on every access.

`Vec` will never automatically shrink itself, even if completely empty. This
ensures no unnecessary allocations or deallocations occur. Emptying a `Vec`
and then filling it back up to the same [`len`](len-and-is-empty.md#len) should incur no calls to
the allocator. If you wish to free up unused memory, use
[`shrink_to_fit`](capacity/shrink-to-fit-and-shrink-to.md#shrink_to_fit) or [`shrink_to`](capacity/shrink-to-fit-and-shrink-to.md#shrink_to).

[`push`](adding-elements/push-and-push-mut.md#push) and [`insert`](adding-elements/insert-and-insert-mut.md#insert) will never (re)allocate if the reported capacity is
sufficient. [`push`](adding-elements/push-and-push-mut.md#push) and [`insert`](adding-elements/insert-and-insert-mut.md#insert) *will* (re)allocate if
[`len == capacity`](len-and-is-empty.md#len). That is, the reported capacity is completely
accurate, and can be relied on. It can even be used to manually free the memory
allocated by a `Vec` if desired. Bulk insertion methods *may* reallocate, even
when not necessary.

`Vec` does not guarantee any particular growth strategy when reallocating
when full, nor when [`reserve`](capacity/reserve-and-reserve-exact.md#reserve) is called. The current strategy is basic
and it may prove desirable to use a non-constant growth factor. Whatever
strategy is used will of course guarantee *O*(1) amortized [`push`](adding-elements/push-and-push-mut.md#push).

It is guaranteed, in order to respect the intentions of the programmer, that
all of `vec![e_1, e_2, ..., e_n]`, `vec![x; n]`, and [`Vec::with_capacity(n)`](construction/with-capacity-and-try-with-capacity.md#with_capacity) produce a `Vec`
that requests an allocation of the exact size needed for precisely `n` elements from the allocator,
and no other size (such as, for example: a size rounded up to the nearest power of 2).
The allocator will return an allocation that is at least as large as requested, but it may be larger.

It is guaranteed that the [`Vec::capacity`](capacity/capacity.md) method returns a value that is at least the requested capacity
and not more than the allocated capacity.

The method [`Vec::shrink_to_fit`](capacity/shrink-to-fit-and-shrink-to.md#shrink_to_fit) will attempt to discard excess capacity an allocator has given to a `Vec`.
If [`len == capacity`](len-and-is-empty.md#len), then a `Vec<T>` can be converted
to and from a [`Box<[T]>`](../../boxed/box-struct/box-struct.md) without reallocating or moving the elements.
`Vec` exploits this fact as much as reasonable when implementing common conversions
such as [`into_boxed_slice`](conversions/into-boxed-slice-and-into-array.md#into_boxed_slice).

`Vec` will not specifically overwrite any data that is removed from it,
but also won't specifically preserve it. Its uninitialized memory is
scratch space that it may use however it wants. It will generally just do
whatever is most efficient or otherwise easy to implement. Do not rely on
removed data to be erased for security purposes. Even if you drop a `Vec`, its
buffer may simply be reused by another allocation. Even if you zero a `Vec`'s memory
first, that might not actually happen because the optimizer does not consider
this a side-effect that must be preserved. There is one case which we will
not break, however: using `unsafe` code to write to the excess capacity,
and then increasing the length to match, is always valid.

Currently, `Vec` does not guarantee the order in which elements are dropped.
The order has changed in the past and may change again.

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L442).
