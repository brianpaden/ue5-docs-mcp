# Shader Library Selection for Apple

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/shader-library-selection-for-apple-in-unreal-engine

> Application Version: 5.8

## Introduction

On Apple platforms, the default behavior is now to use UE's `FMetalIoStoreShaderCodeArchive` for shader storage instead of the `FMetalShaderLibrary` native Metal shader library, bringing UE shader functionality for Apple platforms in line with other platforms.

This includes the following changes:

- **Storage**: `.pak` → `.ucas` (IoStore container).
- **Metallibs**: Previously, fat metallibs (up to 10k shaders each) were built at cook time. Now, only one metallib is built per shader, generated at packaging and grouped into compressed shader groups.
- **Pak chunk rules**: Pak chunk rules now apply; `bGenerateChunks=True + r.ShaderCodeLibrary.PakChunkOverride=1` correctly assigns shaders to pak chunks (this was previously ignored).
- **Shader group compression**: >2:1 ratio.
- **Memory mapping**: You can optionally enable memory mapping (mmap) on iOS when compression is disabled.

### Functionality Comparison

| Feature | Native (old default) | Native MMap\* | Generic Compressed (new default) | Generic MMap\* |
| --- | --- | --- | --- | --- |
| **System memory** | Baseline | Reduced | Baseline | Reduced |
| **Disk usage** | Baseline | Baseline | Reduced (>2×) | Baseline |
| **IAD** **support** | ❌ | ❌ | ✅ | ✅ |
| **Pak chunk rules** | ❌ | ❌ | ✅ | ✅ |

\* iOS-only, requires shader group compression disabled.

### Development Impact

At a high level, these changes affect development for Apple platform in the following ways:

- Builds are smaller due to >2:1 shader compression.
- Chunking now works for shaders.
- Individual asset download (IAD) is now functional.

## Configuration

You can configure which shader library to use by setting it in your `.ini` file.

### Default

The `bSharedMaterialNativeLibraries` command controls which backend is used. It now defaults to `false` (previously, the default was `true`).

- `true`: Uses the old `FMetalShaderLibrary` path (the native Metal shader library, `.pak` storage, no IAD, no pak chunk rules).
- `false`: Uses the new `FMetalIoStoreShaderCodeArchive` path (`.ucas` storage, compression, IAD, pak chunk rules).

You don't need to take action unless your project is explicitly setting the value to `true` — in this case, review whether you still want to keep that setting.

### INI Settings

You can find both `bSharedMaterialNativeLibraries` and the shader group compression filter under `[/Script/UnrealEd.ProjectPackagingSettings]` in your platform-specific game config file (for example, `IOSGame.ini`, `TVOSGame.ini`).

#### Granular Compression Options

If you want to disable compression for use with mmap on iOS, you can optionally keep it on for specific pak chunks using `FilteredShaderGroupCompressionContainers`:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "config",
  "title": "",
  "code_preview": "[/Script/UnrealEd.ProjectPackagingSettings]\nbSharedMaterialNativeLibraries=false\nbFilterShaderGroupCompression=true\n; Optional: keep compression on for these chunks (omit to disable everywhere)\n+FilteredShaderGroupCompressionContainers=pakchunk30\n+FilteredShaderGroupCompressionContainers=pakchunk31",
  "lines_of_code": 6,
  "id": 186712,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODY3MTIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjoyNyswMDowMCJ9--7f4542cb8767794e0b0b718674cc90ee514951de3a16f98b62e3a183fd98d8e0",
  "settings": {
    "is_hidden": false
  }
}
```

#### Enable Memory Mapping (iOS)

The mmap functionality for iOS requires you to also disable compression. Add the following to `{Game}.Target.cs`:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "if (Target.Platform == UnrealTargetPlatform.IOS)\n{\n    GlobalDefinitions.Add(&quot;USE_MMAPPED_SHADERARCHIVE=1&quot;);\n}\n",
  "lines_of_code": 4,
  "id": 186713,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODY3MTMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjoyNyswMDowMCJ9--432776eb37d9b4110bfbd4ca5fad331a957642a08275f2c87c0a4766f9eecc93",
  "settings": {
    "is_hidden": false
  }
}
```
