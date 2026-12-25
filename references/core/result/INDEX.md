# `std::result` module

- Open when a function can fail and its caller should decide what to do with success and failure. [`std::result` module: returning and matching errors](result-module.md).
- Open when the right method for a task is not known and a grouped list of them helps. [`Result` method overview: querying, references, extracting and transforming](method-overview.md).
- Open when a particular method or trait of `Result` is needed. [`std::result::Result` enum: every method and trait](result-enum/INDEX.md).
- Open when the compiler complains that a returned error is ignored, as after a write to a file. [`Result`: handling the `unused_must_use` warning](results-must-be-used.md).
- Open when errors from several calls should be passed up without nested `match` blocks. [`Result`: the `?` operator](the-question-mark-operator.md).
- Open when FFI or unsafe code relies on `Result<T, ()>` being laid out like a non-zero integer or pointer. [`Result`: size and ABI guarantees](representation.md).
- Open when two fallible outcomes are combined and the result for each mix of `Ok` and `Err` must be known. [`Result`: truth tables of `and`, `or`, `and_then` and `or_else`](boolean-operators.md).
- Open when results are compared or sorted and the order of `Ok` and `Err` matters. [`Result`: comparison operators](comparison-operators.md).
- Open when several fallible operations run in an iterator chain and failures should be skipped with `flatten`. [`Result`: using it as an iterator](iterating-over-result.md).
- Open when a whole iterator should fail on the first error. [`Result`: collecting, summing and multiplying iterators of results](collecting-into-result.md).
- Open when the type returned by iterating over an `Ok` value must be named in a field or signature. [`std::result`: iterator structs `Iter`, `IterMut` and `IntoIter`](iter-iter-mut-and-into-iter-structs.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
