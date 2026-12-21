# Changelog

[Semantic Versioning](https://semver.org/)

## [0.3.23] - 2026-12-22

- The ppc64 wheel now uses mimalloc like all the other wheels, instead of the system allocator.

## [0.3.22] - 2026-12-20

- The i686 and armv7 musl wheels are now built with profile-guided optimization too.
- The s390x wheel for glibc older than 2.28 now uses mimalloc too, so it minifies as fast as the others. s390x now has one glibc wheel, tagged `manylinux_2_17`, like the other architectures. Only the ppc64 wheel keeps the system allocator.

## [0.3.21] - 2026-12-19

- Add a wheel for 32-bit Armv6 Linux, for Raspberry Pi OS on the Raspberry Pi 1 and Zero.
- The armv7 and ppc64le wheels for glibc older than 2.28 now use mimalloc too, so they minify as fast as the others. Only the ppc64 wheel and the s390x wheel for glibc older than 2.28 keep the system allocator.
- Each Linux architecture now has one glibc wheel, tagged `manylinux_2_17` (`manylinux_2_31` on RISC-V), in place of separate `manylinux_2_17` and `manylinux_2_28` wheels. It runs on the same systems and just as fast. s390x keeps both.

## [0.3.20] - 2026-12-17

- Build the wheels with profile-guided optimization and mimalloc. Minifying is about 30% faster on glibc Linux, 42-54% faster on macOS and Windows, and about 60% faster on musl. The process takes 7-13 MiB more memory on Linux and 2-6 MiB more on Windows. The manylinux2014 wheels for armv7, ppc64, ppc64le and s390x keep the system allocator.

## [0.3.19] - 2026-11-15

- Declare the MIT license in the package metadata. The wheels and the sdist had no license field, so PyPI showed none and license checkers reported the plugin as unknown.
- Describe the package better on PyPI: a clearer summary, keywords, more classifiers and links to the changelog and the issue tracker.

## [0.3.18] - 2026-10-31

- Add back the `manylinux_2_17` PyPy 3.12 wheels, now tagged for PyPy 8.

## [0.3.17] - 2026-10-22

- Add Linux wheels for PyPy 3.11 on PyPy 8. The Linux PyPy 3.11 wheels were built for PyPy 7.3 only, which PyPy 8 cannot install.
- Drop the `manylinux_2_17` PyPy 3.12 wheels. They were tagged for PyPy 7.3, so no PyPy 3.12 could install them. The `manylinux_2_28` PyPy 3.12 wheels remain.

## [0.3.16] - 2026-10-16

- Publish the wheels for all platforms: 0.3.15 reached PyPI with only some of them.

## [0.3.15] - 2026-10-16

- Cut the plugin's overhead per page from 0.85 to 0.55 µs by passing the options to minify-html once per build instead of with every page.

## [0.3.14] - 2026-10-15

- Upload [PEP 740](https://peps.python.org/pep-0740/) attestations to PyPI, so you can verify that the distributions were published from the GitHub Actions workflow of this repository.

## [0.3.13] - 2026-10-15

- Drop support for Python 3.10.
- Add support for PyPy 3.12 on Windows x86_64.
- Fix the Windows PyPy wheels being tagged for PyPy 7.3, which PyPy 8 could not install.
- Drop PyPy wheels for the musllinux, armv7, ppc64, ppc64le, s390x and riscv64 targets.
- Add riscv64gc-unknown-linux-gnu manylinux_2_39 wheels.
- Ship the licenses of the bundled third-party code in `LICENSE-THIRD-PARTY`.

## [0.3.12] - 2026-10-02

- Add support for Python 3.15 and free-threaded Python 3.15.
- Add support for PyPy 3.12 on Linux and macOS.

## [0.3.11] - 2026-06-13

- Add support for PyPy 3.11 on Windows.
- Drop support for Python 3.13t.

## [0.3.10] - 2026-03-12

- Drop support for Python 3.9.
- Add support for riscv64gc-unknown-linux-musl target.
- Pin mkdocs to <2.

## [0.3.9] - 2025-10-25

- Enable javascript minification (disabled in v0.3.1) as <https://github.com/wilsonzlin/minify-html/issues/225> is fixed.

## [0.3.8] - 2025-10-24

- Fix Python 3.13 and 3.14 builds on Windows.

## [0.3.7] - 2025-10-24

- Bump `minify-html` from v0.16.4 to v0.17.1. See [changelog](https://github.com/wilsonzlin/minify-html/blob/master/CHANGELOG.md#0171).

## [0.3.6] - 2025-10-21

- Add aarch64-pc-windows-msvc target.
- Drop support for PyPy 3.9 and PyPy 3.10.

## [0.3.5] - 2025-10-09

- Add full support for free-threaded Python.
- Add i686-unknown-linux-gnu manylinux_2_28 wheels.

## [0.3.4] - 2025-07-29

- Remove loongarch64-unknown-linux-gnu target as it is not supported by PyPI.

## [0.3.3] - 2025-07-29

- Remove loongarch64-unknown-linux-gnu target as it is not supported by PyPI.

## [0.3.2] - 2025-07-29

- Add CPython 3.14 and free-threaded CPython 3.14 support.
- Add riscv64gc-unknown-linux-gnu and loongarch64-unknown-linux-gnu targets support.
- Don't build x86_64-unknown-linux-gnu and aarch64-unknown-linux-gnu manylinux_2_34 wheels as they are in alpha.

## [0.3.1] - 2025-03-23

- Don't minify javascript until <https://github.com/wilsonzlin/minify-html/issues/225> is fixed.

## [0.3.0] - 2025-03-23

- Bump `minify_html` from v0.15.0 to v0.16.4. Some config options were renamed, see [changelog](https://github.com/wilsonzlin/minify-html/blob/v0.16.4/CHANGELOG.md).

## [0.2.5] - 2025-02-25

- Add support for PyPy 3.11 and free-threaded CPython 3.13.

## [0.2.4] - 2025-02-01

- Require Python >= 3.9.
- Build for more platforms and manylinux versions to improve performance on modern systems.

## [0.2.3] - 2024-08-20

- Add Python 3.13 support.
- Rebuild with updated compiler and dependencies.

## [0.2.2] - 2024-05-18

- Rebuild with updated compiler and dependencies.

## [0.2.1] - 2024-02-21

- Unpin dependencies.
- Don't require typing-extensions on Python >= 3.12.

## [0.2.0] - 2023-12-26

- Bundle `minify-html` with the plugin to avoid depending on the PyPI package. This version uses `minify-html` v0.15.0.
- Lower the minimum required version of Python from 3.8 to 3.7.

## [0.1.0] - 2023-07-08

- Initial release.
