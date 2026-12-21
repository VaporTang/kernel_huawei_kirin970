# Snow community changelog

## Unreleased · 2.0.1

- Keep nine platform probe callbacks and the pmalloc pool list alive after init. Mark six reserved-memory callbacks as boot-only.
- Treat Kirin TEE .cfc.text as code in modpost. Reject section mismatches and verify the linked section flags before packaging.

- Preserve ZYT Studio's synchronous USB FunctionFS fix and Subham Nayak's Python 3 CFC changes. Verify the rule graph against the clean Snow v2.0 source build.
- Build versioned, separate enforcing and permissive kernel packages with Android header v1. Validate each header, payload, configuration and checksum before upload.
- Track community version, source commit and build epoch. Refuse mismatched tags and stale build directories. No hardware validation or stable release yet.

## Upstream · v2.0 · 2022-05-17

[xiaoleGun's original Snow release](https://github.com/xiaoleGun/kernel_huawei_kirin970/releases/tag/v2.0) is the reference for Linux 4.9.200 and the kernel image layout. Historical tags remain unchanged.
