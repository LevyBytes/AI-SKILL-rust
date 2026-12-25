# `std::iter`: infinite iterators

## Infinity

Iterators do not have to be finite. As an example, an open-ended range is
an infinite iterator:

```rust
let numbers = 0..;
```

It is common to use the [`take`](iterator-trait/adapting/take.md) iterator adapter to turn an infinite
iterator into a finite one:

```rust
let numbers = 0..;
let five_numbers = numbers.take(5);

for number in five_numbers {
    println!("{number}");
}
```

This will print the numbers `0` through `4`, each on their own line.

Bear in mind that methods on infinite iterators, even those for which a
result can be determined mathematically in finite time, might not terminate.
Specifically, methods such as [`min`](iterator-trait/folding/max-and-min.md#min), which in the general case require
traversing every element in the iterator, are likely not to return
successfully for any infinite iterators.

```rust,no_run
let ones = std::iter::repeat(1);
let least = ones.min().unwrap(); // Oh no! An infinite loop!
// `ones.min()` causes an infinite loop, so we won't reach this point!
println!("The smallest number one is {least}.");
```

Source: [`iter`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/mod.rs).
