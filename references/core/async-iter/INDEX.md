# `std::async_iter` module

- Open when values arrive over time and the difference between `next` and `poll_next` matters. [`std::async_iter` module: overview and how `AsyncIterator` differs from `Iterator`](async-iter-module.md).
- Open when an async iterator is polled, bounded on or asked how many values remain. [`std::async_iter::AsyncIterator` trait and its methods](async-iterator-trait/INDEX.md).
- Open when writing a struct that holds its own state and yields values through `poll_next`. [`std::async_iter`: implementing an async iterator](implementing-an-async-iterator.md).
- Open when a created async iterator does nothing, or the compiler warns that it is unused. [`std::async_iter`: laziness](laziness.md).
- Open when a type is not an async iterator itself but should turn into one. [`std::async_iter::IntoAsyncIterator` trait](into-async-iterator-trait.md).
- Open when an ordinary iterator must be passed to code that expects an async one. [`std::async_iter`: `from_iter` and `FromIter`](from-iter.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
