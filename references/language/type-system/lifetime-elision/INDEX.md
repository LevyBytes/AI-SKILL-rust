# Lifetime elision

- Open when a signature with references omits its lifetimes, or the compiler asks for a missing specifier. [Lifetime elision in functions](lifetime-elision-in-functions.md).
- Open when `Box<dyn Trait>` means `'static` and `&'a dyn Trait` does not. [Default trait object lifetimes](default-trait-object-lifetimes.md).
- Open when a constant holds references or function pointers without written lifetimes. [`const` and `static` elision](const-and-static-elision.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
