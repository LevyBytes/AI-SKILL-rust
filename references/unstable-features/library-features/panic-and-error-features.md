# Unstable library features: panics, backtraces and the `Error` trait

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `abort_unwind` | `panic::abort_on_unwind` | [#130338](https://github.com/rust-lang/rust/issues/130338) |
| `backtrace_frames` | `BacktraceFrame::fmt`, `Backtrace::frames`, `backtrace::BacktraceFrame` | [#79676](https://github.com/rust-lang/rust/issues/79676) |
| `edition_panic` | no public item | none |
| `error_generic_member_access` | `error::Request`, `Request::fmt`, `error::request_value` and 8 more | [#99301](https://github.com/rust-lang/rust/issues/99301) |
| `error_iter` | `Source::size_hint`, `Source::Item`, `Source::fmt` and 3 more | [#58520](https://github.com/rust-lang/rust/issues/58520) |
| `error_reporter` | `Report::fmt`, `error::Report`, `Report::pretty` and 3 more | [#90172](https://github.com/rust-lang/rust/issues/90172) |
| `error_type_id` | `error::private::Internal` | [#60784](https://github.com/rust-lang/rust/issues/60784) |
| `generic_assert_internals` | no public item | [#44838](https://github.com/rust-lang/rust/issues/44838) |
| `libstd_sys_internals` | `panicking::begin_panic` | none |
| `panic_abort` | no public item | [#32837](https://github.com/rust-lang/rust/issues/32837) |
| `panic_always_abort` | `panic::always_abort` | [#84438](https://github.com/rust-lang/rust/issues/84438) |
| `panic_backtrace_config` | `BacktraceStyle::fmt`, `BacktraceStyle::clone`, `BacktraceStyle::eq` and 3 more | [#93346](https://github.com/rust-lang/rust/issues/93346) |
| `panic_can_unwind` | `PanicInfo::can_unwind`, `PanicHookInfo::can_unwind` | [#92988](https://github.com/rust-lang/rust/issues/92988) |
| `panic_internals` | `panicking::panic_const::panic_const_sub_overflow`, `panicking::panic_const::panic_const_gen_fn_none`, `panicking::panic` and 30 more | none |
| `panic_unwind` | no public item | [#32837](https://github.com/rust-lang/rust/issues/32837) |
| `panic_update_hook` | `panicking::update_hook` | [#92649](https://github.com/rust-lang/rust/issues/92649) |
| `update_panic_count` | no public item | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
