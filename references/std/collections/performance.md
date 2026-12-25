# `std::collections`: cost of operations

## Performance

Choosing the right collection for the job requires an understanding of what
each collection is good at. Here we briefly summarize the performance of
different collections for certain important operations. For further details,
see each type's documentation, and note that the names of actual methods may
differ from the tables below on certain collections.

Throughout the documentation, we will adhere to the following conventions
for operation notation:

* The collection's size is denoted by `n`.
* If a second collection is involved, its size is denoted by `m`.
* Item indices are denoted by `i`.
* Operations which have an *amortized* cost are suffixed with a `*`.
* Operations with an *expected* cost are suffixed with a `~`.

Calling operations that add to a collection will occasionally require a
collection to be resized - an extra operation that takes *O*(*n*) time.

*Amortized* costs are calculated to account for the time cost of such resize
operations *over a sufficiently large series of operations*. An individual
operation may be slower or faster due to the sporadic nature of collection
resizing, however the average cost per operation will approach the amortized
cost.

Rust's collections never automatically shrink, so removal operations aren't
amortized.

[`HashMap`](hash-map/hash-map-struct/hash-map-struct.md) uses *expected* costs. It is theoretically possible, though very
unlikely, for [`HashMap`](hash-map/hash-map-struct/hash-map-struct.md) to experience significantly worse performance than
the expected cost. This is due to the probabilistic nature of hashing - i.e.
it is possible to generate a duplicate hash given some input key that will
require extra computation to correct.

### Cost of Collection Operations

|                | get(i)                 | insert(i)               | remove(i)              | append(Vec(m))    | split_off(i)           | range           | append       |
|----------------|------------------------|-------------------------|------------------------|-------------------|------------------------|-----------------|--------------|
| [`Vec`](../../alloc/vec/vec-struct/vec-struct.md)        | *O*(1)                 | *O*(*n*-*i*)*           | *O*(*n*-*i*)           | *O*(*m*)*         | *O*(*n*-*i*)           | N/A             | N/A          |
| [`VecDeque`](../../alloc/collections/vec-deque/vec-deque-struct/vec-deque-struct.md)   | *O*(1)                 | *O*(min(*i*, *n*-*i*))* | *O*(min(*i*, *n*-*i*)) | *O*(*m*)*         | *O*(min(*i*, *n*-*i*)) | N/A             | N/A          |
| [`LinkedList`](../../alloc/collections/linked-list/linked-list-struct/linked-list-struct.md) | *O*(min(*i*, *n*-*i*)) | *O*(min(*i*, *n*-*i*))  | *O*(min(*i*, *n*-*i*)) | *O*(1)            | *O*(min(*i*, *n*-*i*)) | N/A             | N/A          |
| [`HashMap`](hash-map/hash-map-struct/hash-map-struct.md)    | *O*(1)~                | *O*(1)~*                | *O*(1)~                | N/A               | N/A                    | N/A             | N/A          |
| [`BTreeMap`](../../alloc/collections/btree-map/btree-map-struct/btree-map-struct.md)   | *O*(log(*n*))          | *O*(log(*n*))           | *O*(log(*n*))          | N/A               | N/A                    | *O*(log(*n*))   | *O*(*n*+*m*) |

Note that where ties occur, [`Vec`](../../alloc/vec/vec-struct/vec-struct.md) is generally going to be faster than
[`VecDeque`](../../alloc/collections/vec-deque/vec-deque-struct/vec-deque-struct.md), and [`VecDeque`](../../alloc/collections/vec-deque/vec-deque-struct/vec-deque-struct.md) is generally going to be faster than
[`LinkedList`](../../alloc/collections/linked-list/linked-list-struct/linked-list-struct.md).

For Sets, all operations have the cost of the equivalent Map operation.

Source: [`collections`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/mod.rs).
