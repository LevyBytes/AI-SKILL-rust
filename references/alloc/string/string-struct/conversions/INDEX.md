# `String`: conversions

- Open when unsafe code splits a string into pointer, length and capacity or builds one from them. [`String`: raw parts with `from_raw_parts` and `into_raw_parts`](from-raw-parts-and-into-raw-parts.md).
- Open when an API wants `&[u8]` or a `Vec<u8>` instead of text. [`String`: its UTF-8 bytes with `as_bytes` and `into_bytes`](as-bytes-and-into-bytes.md).
- Open when a `&str` or `&mut str` over the entire text is needed explicitly. [`String`: the whole text as a slice with `as_str` and `as_mut_str`](as-str-and-as-mut-str.md).
- Open when unsafe code edits the bytes behind a string and keeps them valid UTF-8 itself. [`String`: `as_mut_vec`](as-mut-vec.md).
- Open when a string is used up by an iterator that yields its `char`s. [`String`: `into_chars`](into-chars.md).
- Open when finished text should drop its excess capacity and become a `Box<str>`. [`String`: `into_boxed_str`](into-boxed-str.md).
- Open when a string built at run time is needed as `&'static mut str` or `&'static str`. [`String`: `leak`](leak.md).
- Open when a message becomes a boxed error, text is shared through an `Rc`, or a string literal becomes a `String`. [`String`: `From` into `Box<dyn Error>` and `Rc<str>`, and `From<&str>`](boxed-error-and-rc-conversions-and-from-str.md).
- Open when a borrowed string is copied into a new one, or a boxed string slice and a `String` are exchanged. [`String`: `From<&mut str>`, `From<&String>` and conversions with `Box<str>`](from-mut-str-string-reference-and-boxed-str.md).
- Open when a clone-on-write string must be owned, or a `String` is passed where a `Cow` is expected. [`String`: `From` conversions with `Cow<str>`](cow-conversions.md).
- Open when text turns into bytes, is shared between threads, or a single character becomes a string. [`String`: `From` into `Vec<u8>` and `Arc<str>`, and `From<char>`](bytes-char-and-arc-conversions.md).
- Open when a C string or byte vector converts through `try_into` and may fail on invalid UTF-8. [`String`: `TryFrom<CString>` and `TryFrom<Vec<u8>>`](try-from-c-string-and-bytes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
