# Unstable library features: C types, `CStr`, variadic arguments and Objective-C

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `c_size_t` | `ffi::primitives::c_ssize_t`, `ffi::primitives::c_size_t`, `ffi::primitives::c_ptrdiff_t` | [#88345](https://github.com/rust-lang/rust/issues/88345) |
| `c_variadic_int128` | no public item | [#155752](https://github.com/rust-lang/rust/issues/155752) |
| `c_variadic_va_arg_safe` | `ffi::va_list::VaArgSafe` | [#162911](https://github.com/rust-lang/rust/issues/162911) |
| `c_void_variant` | no public item | none |
| `cstr_bytes` | `Bytes::Item`, `Bytes::fmt`, `Bytes::count` and 5 more | [#112115](https://github.com/rust-lang/rust/issues/112115) |
| `cstr_display` | `ffi::c_str::CStr::display`, `ffi::c_str::Display`, `Display::fmt` | [#139984](https://github.com/rust-lang/rust/issues/139984) |
| `cstr_internals` | no public item | none |
| `darwin_objc` | `os::darwin::objc`, `objc_class::fmt`, `os::darwin::objc::class` and 8 more | [#145496](https://github.com/rust-lang/rust/issues/145496) |
| `objc_class_variant` | no public item | none |
| `objc_selector_variant` | no public item | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
