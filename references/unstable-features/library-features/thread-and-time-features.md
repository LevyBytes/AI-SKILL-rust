# Unstable library features: threads, durations and clocks

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `current_thread_id` | `thread::current::current_id` | [#147194](https://github.com/rust-lang/rust/issues/147194) |
| `duration_constants` | `Duration::SECOND`, `Duration::DAY`, `Duration::NANOSECOND` and 5 more | [#57391](https://github.com/rust-lang/rust/issues/57391) |
| `duration_integer_division` | `Duration::div_duration_floor`, `Duration::div_duration_ceil` | [#149573](https://github.com/rust-lang/rust/issues/149573) |
| `duration_millis_float` | `Duration::as_millis_f32`, `Duration::as_millis_f64` | [#122451](https://github.com/rust-lang/rust/issues/122451) |
| `duration_units` | no public item | [#120301](https://github.com/rust-lang/rust/issues/120301) |
| `thread_id_value` | `ThreadId::as_u64` | [#67939](https://github.com/rust-lang/rust/issues/67939) |
| `thread_local_internals` | no public item | none |
| `thread_os_id` | `Thread::os_id` | [#160215](https://github.com/rust-lang/rust/issues/160215) |
| `thread_raw` | `thread::thread::Thread::into_raw`, `thread::thread::Thread::from_raw` | [#97523](https://github.com/rust-lang/rust/issues/97523) |
| `thread_sleep_until` | `thread::functions::sleep_until` | [#113752](https://github.com/rust-lang/rust/issues/113752) |
| `thread_spawn_hook` | `thread::spawnhook::add_spawn_hook`, `thread::builder::Builder::no_hooks` | [#132951](https://github.com/rust-lang/rust/issues/132951) |
| `time_saturating_systemtime` | `SystemTime::saturating_sub`, `SystemTime::saturating_add`, `SystemTime::saturating_duration_since` | [#151199](https://github.com/rust-lang/rust/issues/151199) |
| `time_systemtime_limits` | `time::SystemTime::MIN`, `time::SystemTime::MAX` | [#149067](https://github.com/rust-lang/rust/issues/149067) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
