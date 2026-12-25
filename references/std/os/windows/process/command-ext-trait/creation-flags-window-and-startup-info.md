# `std::os::windows::process::CommandExt`: `creation_flags`, `show_window`, `desktop` and the `startupinfo` methods

## `creation_flags`

```rust
fn creation_flags(&mut self, flags: u32) -> &mut Command
```

Required. Stable since 1.16.0.

Sets the [process creation flags](https://docs.microsoft.com/en-us/windows/win32/procthread/process-creation-flags) to be passed to `CreateProcess`.

These will always be ORed with `CREATE_UNICODE_ENVIRONMENT`.

## `show_window`

```rust
fn show_window(&mut self, cmd_show: u16) -> &mut Command
```

Required. Stable since 1.100.0.

Sets the field `wShowWindow` of [STARTUPINFO](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfow) that is passed to `CreateProcess`.
Allowed values are the ones listed in
<https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-showwindow>

## `desktop`

```rust
fn desktop<S: AsRef<OsStr>>(&mut self, desktop: S) -> &mut Command
```

Required. Nightly-only: `windows_process_extensions_desktop`.

Places the child process on the desktop named `desktop` by setting the
`lpDesktop` field of the [STARTUPINFO](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfow) passed to `CreateProcess`.

The name may be a desktop or a `window-station\desktop` path.

## `startupinfo_fullscreen`

```rust
fn startupinfo_fullscreen(&mut self, enabled: bool) -> &mut Command
```

Required. Nightly-only: `windows_process_extensions_startupinfo`.

When true, sets the `STARTF_RUNFULLSCREEN` flag on the [STARTUPINFO](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfoa) struct before passing it to `CreateProcess`.

## `startupinfo_untrusted_source`

```rust
fn startupinfo_untrusted_source(&mut self, enabled: bool) -> &mut Command
```

Required. Nightly-only: `windows_process_extensions_startupinfo`.

When true, sets the `STARTF_UNTRUSTEDSOURCE` flag on the [STARTUPINFO](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfoa) struct before passing it to `CreateProcess`.

## `startupinfo_force_feedback`

```rust
fn startupinfo_force_feedback(&mut self, enabled: Option<bool>) -> &mut Command
```

Required. Nightly-only: `windows_process_extensions_startupinfo`.

When specified, sets the following flags on the [STARTUPINFO](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfoa) struct before passing it to `CreateProcess`:

- If `Some(true)`, sets `STARTF_FORCEONFEEDBACK`
- If `Some(false)`, sets `STARTF_FORCEOFFFEEDBACK`
- If `None`, does not set any flags

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs#L175).
