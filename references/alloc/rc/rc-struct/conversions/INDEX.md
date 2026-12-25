# `Rc`: conversions

- Open when an `Rc<[T]>` should become an `Rc<[T; N]>` of an exact length. [`Rc`: `into_array`](into-array.md).
- Open when a type-erased shared value should be used as its concrete type again. [`Rc`: `downcast` and `downcast_unchecked` of a shared `dyn Any`](downcast-and-downcast-unchecked.md).
- Open when `into()` should make a shared `CStr`, value or slice. [`Rc`: `From` C strings, a plain value and an array](from-c-string-value-and-array.md).
- Open when borrowed elements or text are copied into a new shared allocation. [`Rc`: `From<&[T]>`, `From<&mut [T]>`, `From<&str>` and `From<&mut str>`](from-slices-and-str.md).
- Open when an owned heap value moves into shared ownership. [`Rc`: `From<String>`, `From<Box<T>>`, `From<Vec<T>>` and `From<Cow<B>>`](from-string-box-vec-and-cow.md).
- Open when shared text is needed as bytes, or a type that implements `LocalWake` becomes a waker. [`Rc`: `From` into `Rc<[u8]>`, `LocalWaker` and `RawWaker`](into-bytes-and-wakers.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
