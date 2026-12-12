# Windows ARM64 Support

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/windows-arm64-support-in-unreal-engine-5-8

> Application Version: 5.8

This page covers how to build and deploy game targets to Windows on ARM64 hardware.

This covers two ARM64 variants:

- **ARM64**: Native ARM64 code. Produces the most efficient binaries for ARM64 hardware and is the recommended choice for dedicated ARM64 game builds.
- **ARM64EC** (Emulation Compatible): ARM64 code that can interoperate with x64 DLLs in the same process. Useful when your project depends on third-party plugins or middleware that only ships x64 binaries. ARM64EC binaries carry a small overhead compared to pure ARM64 due to x64 interop support.

You can also produce a **combined arm64+x64 build**, which packages two side-by-side executables. The UE bootstrapper launches the correct one based on the machine's architecture.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This support is for game targets only. The Unreal Editor is not supported on ARM64.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

## Prerequisites

- A Windows on ARM64 development or test PC
- Visual Studio 2022 with the **ARM64 build tools** component installed (available in the Visual Studio Installer under Individual Components)

## Building via the Editor

Select **Platforms > Package Project > Windows** from the main editor toolbar, then select the target architecture:

- `x64`
- `arm64`
- `arm64ec`

Then select **Platforms > Package Project** to start packaging.

The **Project Launcher** (accessible via **Platforms > Project Launcher**) supports creating and saving custom launch profiles for ARM64 builds.

Combined builds (`arm64+x64`, `x64+arm64ec`) require the command line.

## Building via RunUAT BuildCookRun

### Single-Architecture Builds

To build for arm64, add the -clientarchitecture parameter to BuildCookRun:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "-clientarchitecture=arm64",
  "lines_of_code": 1,
  "id": 184817,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODQ4MTcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0NTowMiswMDowMCJ9--80451f763455abf243afef25c22c4203bb1c882cee5b60c1c2d7516d94ca4b51",
  "settings": {
    "is_hidden": false
  }
}
```

or

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "-clientarchitecture=arm64ec",
  "lines_of_code": 1,
  "id": 184818,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODQ4MTgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0NTowMiswMDowMCJ9--513d3ba5053bb1eb1bd36b53068e83000e930b4184f4ba38a6973e451dda5549",
  "settings": {
    "is_hidden": false
  }
}
```

### Combined Architecture Builds

Combined builds package two side-by-side executables; the UE bootstrapper selects the correct one at launch. Use `-clientarchitecture=arm64+x64` to produce a build that includes both a native ARM64 executable and an x64 executable:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "Engine\\Build\\BatchFiles\\RunUAT.bat BuildCookRun\n  -project=MyGame\\MyGame.uproject\n  -platform=Win64\n  -clientarchitecture=arm64+x64\n  -build -cook -stage -pak\n",
  "lines_of_code": 5,
  "id": 184819,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODQ4MTksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0NTowMiswMDowMCJ9--3cf76f9d25c400692477b91043ede87d73d18d6a2f7843466c3a5b0e70c6f9c3",
  "settings": {
    "is_hidden": false
  }
}
```

Use `-clientarchitecture=x64+arm64ec` to combine x64 with ARM64EC instead.

## Windows ARM64 PC GDK Support

ARM64 game targets are supported with the Microsoft GDK Plug-ins when using the April 2026 GDK or later. Install the April 2026 GDK, then build with `-platform=Win64 -clientarchitecture=arm64` as described above. No additional project configuration is required.

## Known Limitations

- **ARM64 Editor**: The native ARM64 and ARM64EC editor builds are not supported. While it is possible to run the x64 editor on ARM64, the recommended workflow is to develop on an x64 PC and deploy game builds to ARM64 hardware for testing.
- **Clang**: Clang is not supported for Windows ARM64 and ARM64EC targets. Use MSVC to build these targets.
