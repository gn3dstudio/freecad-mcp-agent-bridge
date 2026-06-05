# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.0] - 2026-06-05
### Added
- Added Python validation example `example_usage.py` in `examples/`.
- Created detailed XML-RPC troubleshooting guidelines in `docs/troubleshooting.md`.
- Added academic CITATION.cff and MIT License files.

### Changed
- Replaced hardcoded local developer paths in configuration documentation with clean placeholders.

## [1.1.0] - 2026-05-15
### Added
- Added support for custom labels on generated parts (`create_box_part`, `create_cylinder_part`, `create_bracket_part`).
- Implemented automated Boolean Cut operations within the bracket tool.

### Changed
- Improved error descriptions for lost XML-RPC target connections.

## [1.0.0] - 2026-04-10
### Added
- Initial release featuring:
  - FastMCP bridge server script (`bridge.py`).
  - Stdio based Model Context Protocol tool routing.
  - Custom FreeCAD console execution wrapper.
