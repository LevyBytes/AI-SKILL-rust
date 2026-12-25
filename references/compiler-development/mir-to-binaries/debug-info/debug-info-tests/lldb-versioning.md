# Debug info tests: Apple and LLVM LLDB versions

## LLDB versioning

Apple distributes a fork of LLDB with Xcode that contains Swift support.
This fork of LLDB does not use the same versioning scheme as LLVM's LLDB:

```
# Apple:
lldb-1703.0.236.21 Apple Swift version 6.2.3 (swiftlang-6.2.3.3.21 clang-1700.6.3.2)
# LLVM:
lldb version 22.1.2 (https://github.com/llvm/llvm-project revision 1ab49a973e210e97d61e5db6557180dcb92c3e98)
  clang revision 1ab49a973e210e97d61e5db6557180dcb92c3e98
  llvm revision 1ab49a973e210e97d61e5db6557180dcb92c3e98
```

It does not appear that the Apple LLDB's version is derived from LLVM's version, so we cannot easily
or automatically convert between the two.
Luckily, we can still check the base LLVM version manually
by checking the appropriate release branch in the Swift LLVM repo.
For our example above, no branch exists for `Swift 6.2.3`, but there is one for `6.2.2`.
The LLVM version is located in
[`llvm/utils/gn/secondary/llvm/version.gni`](https://github.com/swiftlang/llvm-project/blob/swift/release/6.2.2/llvm/utils/gn/secondary/llvm/version.gni).
As we can see from that example, the Apple LLDB version above corresponds to (roughly) LLVM LLDB
`19.1.5`.

This can be useful when diagnosing or writing new tests, as it allows us to get a better idea of
what features are available in the Apple LLDB used in CI.
For example, LLDB 19 was the first version to support Type Recognizer functions,
so we can assume our example Apple LLDB supports them.

Source: [`testing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/testing.md#lldb-versioning).
