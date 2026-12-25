# `std::collections`: capacity management

## Correct and Efficient Usage of Collections

Of course, knowing which collection is the right one for the job doesn't
instantly permit you to use it correctly. Here are some quick tips for
efficient and correct usage of the standard collections in general. If
you're interested in how to use a specific collection in particular, consult
its documentation for detailed discussion and code examples.

## Capacity Management

Many collections provide several constructors and methods that refer to
"capacity". These collections are generally built on top of an array.
Optimally, this array would be exactly the right size to fit only the
elements stored in the collection, but for the collection to do this would
be very inefficient. If the backing array was exactly the right size at all
times, then every time an element is inserted, the collection would have to
grow the array to fit it. Due to the way memory is allocated and managed on
most computers, this would almost surely require allocating an entirely new
array and copying every single element from the old one into the new one.
Hopefully you can see that this wouldn't be very efficient to do on every
operation.

Most collections therefore use an *amortized* allocation strategy. They
generally let themselves have a fair amount of unoccupied space so that they
only have to grow on occasion. When they do grow, they allocate a
substantially larger array to move the elements into so that it will take a
while for another grow to be required. While this strategy is great in
general, it would be even better if the collection *never* had to resize its
backing array. Unfortunately, the collection itself doesn't have enough
information to do this itself. Therefore, it is up to us programmers to give
it hints.

Any `with_capacity` constructor will instruct the collection to allocate
enough space for the specified number of elements. Ideally this will be for
exactly that many elements, but some implementation details may prevent
this. See collection-specific documentation for details. In general, use
`with_capacity` when you know exactly how many elements will be inserted, or
at least have a reasonable upper-bound on that number.

When anticipating a large influx of elements, the `reserve` family of
methods can be used to hint to the collection how much room it should make
for the coming items. As with `with_capacity`, the precise behavior of
these methods will be specific to the collection of interest.

For optimal performance, collections will generally avoid shrinking
themselves. If you believe that a collection will not soon contain any more
elements, or just really need the memory, the `shrink_to_fit` method prompts
the collection to shrink the backing array to the minimum size capable of
holding its elements.

Finally, if ever you're interested in what the actual capacity of the
collection is, most collections provide a `capacity` method to query this
information on demand. This can be useful for debugging purposes, or for
use with the `reserve` methods.

Source: [`collections`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/mod.rs).
