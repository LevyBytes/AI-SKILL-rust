# Unstable library features: futures, wakers, async iterators and coroutines

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `async_gen_internals` | no public item | none |
| `async_iter_from_iter` | `FromIter::clone`, `FromIter::size_hint`, `async_iter::from_iter::from_iter` and 4 more | [#81798](https://github.com/rust-lang/rust/issues/81798) |
| `async_iterator` | `async_iter`, `&mut S::size_hint`, `AssertUnwindSafe::size_hint` and 21 more | [#79024](https://github.com/rust-lang/rust/issues/79024) |
| `context_ext` | `ContextBuilder::waker`, `Context::ext`, `ContextBuilder::from` and 1 more | [#123392](https://github.com/rust-lang/rust/issues/123392) |
| `coroutine_trait` | `CoroutineState::fmt`, `&mut G::Yield`, `Coroutine::Return` and 20 more | [#43122](https://github.com/rust-lang/rust/issues/43122) |
| `future_join` | `future::join::join`, `future::join::MaybeDone` | [#91642](https://github.com/rust-lang/rust/issues/91642) |
| `gen_future` | no public item | none |
| `local_waker` | `task::wake::ContextBuilder`, `task::wake::LocalWaker::will_wake`, `LocalWaker::data` and 22 more | [#118959](https://github.com/rust-lang/rust/issues/118959) |
| `waker_fn` | `task::waker_fn`, `task::local_waker_fn` | [#149580](https://github.com/rust-lang/rust/issues/149580) |
| `waker_from_fn_ptr` | `Waker::from_fn_ptr`, `LocalWaker::from_fn_ptr` | [#148457](https://github.com/rust-lang/rust/issues/148457) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
