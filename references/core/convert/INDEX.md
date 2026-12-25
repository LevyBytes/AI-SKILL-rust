# `std::convert` module: `From`, `Into`, `TryFrom`, `AsRef` and `AsMut`

- Open when choosing between a cheap reference conversion, one that consumes the value and one that can fail. [`std::convert` module: which conversion trait to implement](convert-module.md).
- Open when a conversion that cannot fail is implemented or called, which also gives `into()` and `?` on errors. [`std::convert::From` trait](from-trait/INDEX.md).
- Open when a function should accept anything convertible to its type, or a conversion cannot be written with `From`. [`std::convert::Into` trait](into-trait.md).
- Open when a conversion may fail, such as narrowing an integer or validating a value. [`std::convert::TryFrom` trait](try-from-trait.md).
- Open when `try_into()` is called or used as a bound, for example to turn a slice into an array. [`std::convert::TryInto` trait](try-into-trait.md).
- Open when a function should accept anything that can lend a `&T`, such as `&str` and `String`. [`std::convert::AsRef` trait](as-ref-trait/INDEX.md).
- Open when a function should accept several types that can lend a `&mut T`, such as `Vec<T>` and `Box<[T]>`. [`std::convert::AsMut` trait](as-mut-trait.md).
- Open when the exact signature is needed for an implementation or call. [`AsMut`: the `as_mut` method](as-mut-method.md).
- Open when generic code bounds the target type of a float `cast` or `to_int_unchecked`. [`std::convert::FloatToFloat` and `FloatToInt` traits](float-to-float-and-float-to-int-traits.md).
- Open when implementing, calling or bounding on `BoundedCastFromInt`: conversion between integers, wrapping around or saturating at the target type's boundaries. [`std::convert::BoundedCastFromInt` trait](bounded-cast-from-int-trait.md).
- Open when implementing, calling or bounding on `CheckedCastFromInt`: fallible conversion between integers. [`std::convert::CheckedCastFromInt` trait](checked-cast-from-int-trait.md).
- Open when working with `Infallible`, the error type for errors that can never happen. [`std::convert::Infallible` type alias](infallible-alias.md).
- Open when a closure slot must do nothing, as in `filter_map(identity)`. [`std::convert::identity` function](identity-function.md).
- Open when it is unclear where an `into()` comes from, or which of the two traits to implement. [`Into` for every type that has `From`](blanket-into-from-from.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
