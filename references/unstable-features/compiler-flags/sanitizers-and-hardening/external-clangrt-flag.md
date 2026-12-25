# `-Z external-clangrt` compiler flag

This option controls whether the compiler links in its own runtime library for
[sanitizers](sanitizer-flag.md). Passing this flag makes the compiler *not* link
its own library. For more information, see the section in the sanitizers doc on
[working with other languages.](sanitizer-builds-with-std-c-libraries-and-build-scripts.md#working-with-other-languages)

Source: [`external-clangrt`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/external-clangrt.html).
