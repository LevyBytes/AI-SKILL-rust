# `std::borrow::Cow` enum, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `Cow`, a clone-on-write smart pointer. [`std::borrow::Cow` enum](cow-enum.md).
- Open when code must tell whether a clone-on-write value has been cloned yet. [`Cow`: the variants `Borrowed` and `Owned`, `is_borrowed` and `is_owned`](variants-is-borrowed-and-is-owned.md).
- Open when a clone-on-write value is about to be changed and is cloned only if it is still borrowed. [`Cow`: `to_mut`](to-mut.md).
- Open when a clone-on-write value must become a `String`, `Vec` or other owned type. [`Cow`: `into_owned`](into-owned.md).
- Open when a `Cow` should start as the default value of its owned type. [`Cow` implementations of `Default`](impl-default.md).
- Open when a clone-on-write slice or string is boxed, or serves as a thread-safe error message. [`Cow`: `From` into `Box<[T]>`, `Box<str>` and `Box<dyn Error + Send + Sync>`](into-box-and-send-sync-error.md).
- Open when a C string is wrapped in or taken out of a `Cow`, or clone-on-write text becomes an error. [`Cow`: `From` conversions with `CString`, `&CStr` and `Box<CStr>`, and into `Box<dyn Error>`](c-string-conversions-and-boxed-error.md).
- Open when borrowed text is wrapped without a copy, or a clone-on-write value moves into an `Rc` or a `String`. [`Cow`: `From<&CString>` and `From<&str>`, and into `Rc` and `String`](from-c-string-and-str-into-rc-and-string.md).
- Open when an owned string or a borrowed slice is passed where a `Cow` is expected, or a clone-on-write value is shared between threads. [`Cow`: `From<String>`, `From<&String>` and `From<&[T]>`, and into `Arc`](from-string-and-slice-into-arc.md).
- Open when an array or vector is passed where a `Cow<[T]>` is expected, or a clone-on-write slice must become a vector. [`Cow`: `From<&[T; N]>`, `From<Vec<T>>` and `From<&Vec<T>>`, and into `Vec`](from-array-and-vec-into-vec.md).
- Open when a `Cow` is dereferenced, extended with `+=` or converted, and it matters which types support that. [Traits implemented by `Cow`: operator and conversion](operator-conversion-impls.md).
- Open when a `Cow` is compared, printed or collected from an iterator, and it matters which types support that. [Traits implemented by `Cow`: comparison and marker, formatting and iterator](comparison-formatting-iterator-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
