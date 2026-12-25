# `std::array` module: building arrays and iterating them by value

- Open when each array element is computed from its index. [`std::array::from_fn` function](from-fn-function.md).
- Open when computing an array element may fail and the first failure should be returned. [`std::array::try_from_fn` function](try-from-fn-function.md).
- Open when a value without `Copy` must fill an array. [`std::array::repeat` function](repeat-function.md).
- Open when an array is iterated by value and the iterator is named, built or inspected. [`std::array::IntoIter` struct, with its methods](into-iter-struct/INDEX.md).
- Open when looking for the module page that leads to the array primitive type. [`std::array` module](array-module.md).
- Open when working with `TryFromSliceError`, the error type returned when a conversion from a slice to an array fails. [`std::array::TryFromSliceError` struct](try-from-slice-error-struct.md).
- Open when a reference to one value must be passed where `&[T; 1]` or `&mut [T; 1]` is expected. [`std::array::from_ref` and `from_mut`](from-ref-and-from-mut-functions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
