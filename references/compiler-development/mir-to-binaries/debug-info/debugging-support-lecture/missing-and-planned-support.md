# Debugging support lecture: missing pieces and future work

## Developer notes

This section is from the talk about certain aspects of development.

## What is missing

### Code signing for LLDB debug server on macOS

According to Wikipedia, [System Integrity Protection](https://en.wikipedia.org/wiki/System_Integrity_Protection) is

> System Integrity Protection (SIP, sometimes referred to as rootless) is a security feature
> of Apple's macOS operating system introduced in OS X El Capitan. It comprises a number of
> mechanisms that are enforced by the kernel. A centerpiece is the protection of system-owned
> files and directories against modifications by processes without a specific "entitlement",
> even when executed by the root user or a user with root privileges (sudo).

It prevents processes using `ptrace` syscall.
If a process wants to use `ptrace` it has to be code signed.
The certificate that signs it has to be trusted on your machine.

See [Apple developer documentation for System Integrity Protection](https://developer.apple.com/library/archive/releasenotes/MacOSX/WhatsNewInOSX/Articles/MacOSX10_11.html#//apple_ref/doc/uid/TP40016227-SW11).

We may need to sign up with Apple and get the keys to do this signing.
Tom has looked into if Mozilla cannot do this because it is at the maximum number of
keys it is allowed to sign.
Tom does not know if Mozilla could get more keys.

Alternatively, Tom suggests that maybe a Rust legal entity is needed to get the keys via Apple.
This problem is not technical in nature.
If we had such a key, we could sign GDB as well and ship that.

### DWARF and Traits

Rust traits are not emitted into DWARF at all.
The impact of this is calling a method `x.method()` does not work as-is.
The reason being that method is implemented by a trait, as opposed to a type.
That information is not present, so finding trait methods is missing.

DWARF has a notion of interface types (possibly added for Java).
Tom's idea was to use this interface type as traits.

DWARF only deals with concrete names, not the reference types.
So, a given implementation of a
trait for a type would be one of these interfaces (`DW_tag_interface` type).
Also, the type for which it is implemented would describe all the interfaces this type implements.
This requires a DWARF extension.

Issue on GitHub: [https://github.com/rust-lang/rust/issues/33014](https://github.com/rust-lang/rust/issues/33014)

## Future work

### Name mangling changes

* New demangler in `libiberty` (gcc source tree).
* New demangler in LLVM or LLDB.

**TODO**: Check the location of the demangler source.
[#1157](https://github.com/rust-lang/rustc-dev-guide/issues/1157)

### Reuse Rust compiler for expressions

This is an important idea because debuggers by and large do not try to implement type inference.
You need to be much more explicit when you type into the debugger than your actual source code.
So, you cannot just copy and paste an expression from your source
code to debugger and expect the same answer, but this would be nice.
This can be helped by using compiler.

It is certainly doable, but it is a large project.
You certainly need a bridge to the debugger because the debugger alone has access to the memory.
Both GDB (gcc) and LLDB (clang) have this feature.
LLDB uses Clang to compile code to JIT and GDB can do the same with GCC.

Both debuggers expression evaluation implement both a superset and a subset of Rust.
They implement just the expression language,
but they also add some extensions like GDB has convenience variables.
Therefore, if you are taking this route,
then you not only need to do this bridge,
but may have to add some mode to let the compiler understand some extensions.

Source: [`debugging-support-in-rustc`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debugging-support-in-rustc.md#developer-notes).
