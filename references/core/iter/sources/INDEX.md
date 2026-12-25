# Functions that create iterators

- Open when one branch has nothing to yield but must return the same iterator type. [`std::iter::empty` and `Empty`: an iterator without elements](empty-function-and-struct.md).
- Open when the values a coroutine yields should be consumed with a `for` loop or adapters. [`std::iter::from_coroutine` and `FromCoroutine`](from-coroutine-function-and-struct.md).
- Open when a custom iterator only needs captured state and no type of its own. [`std::iter::from_fn` and `FromFn`: an iterator from a closure](from-fn-function-and-struct.md).
- Open when a single existing value must be chained before or after other items. [`std::iter::once` and `Once`: an iterator with one element](once-function-and-struct.md).
- Open when a single item is costly to make and should be built only if it is asked for. [`std::iter::once_with` and `OnceWith`: one element computed on demand](once-with-function-and-struct.md).
- Open when the type returned by `repeat` must be named, or `last` or `count` on it panics. [`std::iter::Repeat` struct](repeat-struct.md).
- Open when a value is needed exactly `n` times and the original should be moved into the last one. [`std::iter::repeat_n` and `RepeatN`: a fixed number of copies](repeat-n-function-and-struct.md).
- Open when each item must be produced fresh, such as random numbers or values without `Clone`. [`std::iter::repeat_with` and `RepeatWith`: endless calls of a closure](repeat-with-function-and-struct.md).
- Open when a sequence such as powers of ten or a chain of parents follows from its first value. [`std::iter::successors` and `Successors`: each item from the one before](successors-function-and-struct.md).
- Open when the same cloneable value is needed over and over, often limited with `take` or paired with `zip`. [`std::iter::repeat` function: endless copies of a value](repeat-function.md).
- Open when an iterator should be written as a block with `yield` statements. [`std::iter::iter!` macro: closures that yield](iter-macro.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
