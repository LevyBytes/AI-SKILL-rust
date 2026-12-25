# Notification groups for operating systems: Windows, Apple, Fuchsia and Rust for Linux

## Windows notification group

**GitHub Label:** [O-Windows](https://github.com/rust-lang/rust/labels/O-Windows)  
**Ping command:** `@rustbot ping windows`

This list will be used to ask for help both in diagnosing and testing
Windows-related issues as well as suggestions on how to resolve
interesting questions regarding our Windows support.

The group also has an associated Zulip channel ([`#t-compiler/windows`](https://rust-lang.zulipchat.com/#streams/242869/t-compiler.2Fwindows))
where people can go to pose questions and discuss Windows-specific topics.

To get a better idea for what the group will do, here are some
examples of the kinds of questions where we would have reached out to
the group for advice in determining the best course of action:

* Which versions of MinGW should we support?
* Should we remove the legacy InnoSetup GUI installer? [#72569](https://github.com/rust-lang/rust/pull/72569)
* What names should we use for static libraries on Windows?
  [#29520](https://github.com/rust-lang/rust/pull/29520)

So, if you are interested in participating, please sign up for the Windows group!
To do so, open a PR against the [rust-lang/team](https://github.com/rust-lang/team) repository.
Just [follow this example](https://github.com/rust-lang/team/pull/348/), but change the username to your own!

## Apple notification group

**GitHub Labels:** [O-macos](https://github.com/rust-lang/rust/labels/O-macos), [O-ios](https://github.com/rust-lang/rust/labels/O-ios), [O-tvos](https://github.com/rust-lang/rust/labels/O-tvos), [O-watchos](https://github.com/rust-lang/rust/labels/O-watchos) and [O-visionos](https://github.com/rust-lang/rust/labels/O-visionos)  
**Ping command:** `@rustbot ping apple`

This list will be used to ask for help both in diagnosing and testing
Apple-related issues as well as suggestions on how to resolve interesting
questions regarding our macOS/iOS/tvOS/watchOS/visionOS support.

To get a better idea for what the group will do, here are some examples of the
kinds of questions where we would have reached out to the group for advice in
determining the best course of action:

* Raising the minimum supported versions (e.g. [#104385](https://github.com/rust-lang/rust/pull/104385))
* Additional Apple targets (e.g. [#121419](https://github.com/rust-lang/rust/pull/121419))
* Obscure Xcode linker details (e.g. [#121430](https://github.com/rust-lang/rust/pull/121430))

### Deployment targets

Apple platforms have a concept of "deployment target", controlled with the
`*_DEPLOYMENT_TARGET` environment variables, and specifies the minimum OS
version that a binary runs on.

Using an API from a newer OS version in the standard library than the default
that `rustc` uses will result in either a static or a dynamic linker error.
For this reason, try to suggest that people document on `extern "C"` APIs
which OS version they were introduced with, and if that's newer than the
current default used by `rustc`, suggest to use weak linking.

### The App Store and private APIs

Apple are very protective about using undocumented APIs, so it's important
that whenever a change uses a new function, that they are verified to actually
be public API, as even just mentioning undocumented APIs in the binary
(without calling it) can lead to rejections from the App Store.

For example, Darwin / the XNU kernel actually has futex syscalls, but we can't
use them in `std` because they are not public API.

In general, for an API to be considered public by Apple, it has to:

- Appear in a public header (i.e. one distributed with Xcode, and found for
  the specific platform under `xcrun --show-sdk-path --sdk $SDK`).
- Have an availability attribute on it (like `__API_AVAILABLE`,
  `API_AVAILABLE` or similar).

## Fuchsia notification group

**GitHub Label:** [O-fuchsia](https://github.com/rust-lang/rust/labels/O-fuchsia)  
**Ping command:** `@rustbot ping fuchsia`

This list will be used to notify [Fuchsia](../../building-and-debugging-rustc/testing-the-compiler/ecosystem-testing/fuchsia-ci-job.md) maintainers
when the compiler or the standard library changes in a way that would break the Fuchsia integration.

## Rust for Linux notification group

**GitHub Label:** [A-rust-for-linux](https://github.com/rust-lang/rust/labels/A-rust-for-linux)  
**Ping command:** `@rustbot ping rfl`

This list will be used to notify [Rust for Linux (RfL)](https://rust-for-linux.com/) maintainers
when the compiler or the standard library changes in a way that would
break Rust for Linux, since it depends on several unstable flags and features.
The RfL maintainers should then ideally provide support
for resolving the breakage or decide to temporarily accept the breakage
and unblock CI by temporarily removing the RfL CI jobs.

The group also has an associated Zulip channel ([`#rust-for-linux`](https://rust-lang.zulipchat.com/#narrow/stream/425075-rust-for-linux))
where people can go to ask questions and discuss topics related to Rust for Linux.

If you are interested in participating, please sign up for the
Rust for Linux group on [Zulip](https://rust-lang.zulipchat.com/#narrow/stream/425075-rust-for-linux)!

Source: [`windows`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/notification-groups/windows.md), [`apple`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/notification-groups/apple.md), [`fuchsia`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/notification-groups/fuchsia.md), [`rust-for-linux`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/notification-groups/rust-for-linux.md).
