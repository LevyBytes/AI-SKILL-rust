# `Box`: conversions

- Open when a `Box<[T]>` or `Vec<T>` must become a `Box<[T; N]>` of an exact length, or a single boxed value a slice. [`Box`: boxed slices and arrays with `into_boxed_slice`, `into_array` and `TryFrom`](boxed-slices-and-boxed-arrays.md).
- Open when `into()` should box a value, copy a slice into a `Box<[T]>`, or pin an existing box. [`Box`: `From<T>`, `From<&[T]>` and `From<Box<T>>` for `Pin<Box<T>>`](from-value-slice-and-into-pin.md).
- Open when a mutable slice, a clone-on-write slice or a string slice is copied into a boxed slice or `Box<str>`. [`Box`: `From<&mut [T]>`, `From<Cow<[T]>>`, `From<&str>` and `From<&mut str>`](from-mut-slice-cow-slice-and-str.md).
- Open when clone-on-write text becomes a `Box<str>`, a boxed string its bytes, or an array a boxed slice. [`Box`: `From<Cow<str>>`, `From<Box<str>>` for `Box<[u8]>` and `From<[T; N]>`](from-cow-str-boxed-str-and-array.md).
- Open when `?` converts a concrete error type into a boxed error. [`Box`: `From<E>` for `Box<dyn Error>` and `Box<dyn Error + Send + Sync>`](error-into-boxed-dyn-error.md).
- Open when a plain text message is returned as an error, for example with `Err("...".into())`. [`Box`: `From<String>` and `From<&str>` for `Box<dyn Error>`](string-and-str-into-boxed-dyn-error.md).
- Open when clone-on-write text serves as a boxed error, or a borrowed C string needs an owned `Box<CStr>`. [`Box`: `From<Cow<str>>` for `Box<dyn Error>`, and `Box<CStr>` from `&CStr`, `&mut CStr` and `Cow<CStr>`](from-cow-into-boxed-error-and-c-str.md).
- Open when a boxed value moves into an `Rc`, or a `Box<str>` or `Box<CStr>` is exchanged with its growable or owned string type. [`Box`: `From` conversions with `CString`, `Rc` and `String`](c-string-rc-and-string-conversions.md).
- Open when a boxed value moves into an `Arc`, or a boxed slice and a vector are turned into each other. [`Box`: `From` conversions with `Arc` and `Vec`](arc-and-vec-conversions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
