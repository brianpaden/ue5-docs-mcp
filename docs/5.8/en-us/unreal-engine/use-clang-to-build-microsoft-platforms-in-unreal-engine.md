# Use Clang to Build Microsoft Platforms

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/use-clang-to-build-microsoft-platforms-in-unreal-engine

> Application Version: 5.8

Specify Clang options through build configuration, command-line arguments, or engine configuration.

**Unreal Engine (UE)** supports using the **Clang** compiler on Windows to build [supported Microsoft platforms](sharing-and-releasing-projects-for-unreal-engine.md). You can enable Clang with:

- [Build Configuration](use-clang-to-build-microsoft-platforms-in-unreal-engine.md)
- [Command-Line Arguments](use-clang-to-build-microsoft-platforms-in-unreal-engine.md)
- [Engine Configuration](use-clang-to-build-microsoft-platforms-in-unreal-engine.md)

This page also includes a table of additional options, such as specifying:

- Clang linker
- Clang version
- MSVC version
- Toolchain version

For more information, see the [Additional Options](use-clang-to-build-microsoft-platforms-in-unreal-engine.md) section below. As of UE 5.3, the latest supported version of Clang is [Clang 16](https://releases.llvm.org/16.0.0/tools/clang/docs/index.html).

## What is Clang

Clang is a front-end compiler that compiles C, C++, Objective-C, and Objective-C++ into machine code. Clang is an alternative to the MSVC (Microsoft Visual C++) compiler.

## Install Clang

You can install Clang through [Visual Studio](https://learn.microsoft.com/en-us/cpp/build/clang-support-msbuild?view=msvc-170) or directly from the [LLVM Downloads](https://releases.llvm.org/download.html) page.

## Enable Clang

Once you have installed Clang, follow any one of the methods below to enable Clang in your Unreal Engine project.

### Build Configuration

To enable Clang in [Build Configuration](build-configuration-for-unreal-engine.md), navigate to an engine `BuildConfiguration.xml` file, and add the following:

```cpp
<?xml version="1.0" encoding="utf-8" ?>
<Configuration xmlns="https://www.unrealengine.com/BuildConfiguration">
	...
	<WindowsPlatform>
      		<Compiler>Clang</Compiler>
	</WindowsPlatform>
...
</Configuration>
```

### Command-Line Arguments

To enable Clang with [Command-Line Arguments](commandline-arguments-in-unreal-engine.md), pass the `-Compiler=Clang` option.

### Engine Configuration

To enable Clang in [Engine Configuration](configuration-files-in-unreal-engine.md), navigate to an engine configuration file, such as `DefaultEngine.ini`, and add the following:

```cpp
[/Script/WindowsTargetPlatform.WindowsTargetSettings]
Compiler=Clang
```

## Additional Options

The following options assume that:

- Build Configuration options are added inside the `<WindowsPlatform>...</WindowsPlatform>` section of `BuildConfiguration.xml`.
- Engine Configuration options are added to the `[/Script/WindowsTargetPlatform.WindowsTargetSettings]` section of an engine configuration file, such as `DefaultEngine.ini`.

| Option | Build Configuration | Command-Line Argument | Engine Configuration |
| --- | --- | --- | --- |
| Clang linker | `<bAllowClangLinker>true</bAllowClangLinker>` | `-ClangLinker` | `bAllowClangLinker=true` |
| Clang Compiler Version | `<CompilerVersion>Latest</CompilerVersion>` | `-CompilerVersion=Latest` | `CompilerVersion=Latest` |
| MSVC Version | `<Toolchain>VisualStudio2022</VisualStudio>` | `-VCToolchain=VisualStudio2022` | `Toolchain=VisualStudio2022` |
| Toolchain Version | `<ToolchainVersion>Latest</ToolchainVersion>` | `-VCToolchainVersion=Latest` | `ToolchainVersion=Latest` |

### Clang Linker

The Clang Linker is a boolean option that determines whether the Clang Linker is used when compiling with Clang.

### Clang Compiler Version

The Clang compiler version is a string option that determines which version of the specified compiler is used. The options include:

- Specific version number: Use the exact version specified, for example, "16.0.0".
- Latest: Use the newest installed version.

### MSVC Version

The MSVC Toolchain is a string option that determines which toolchain is used. The options include:

- VisualStudio2022

### Toolchain Version

The Toolchain version is a string option that determines which version of the MSVC toolchain is used. The options include:

- Specific version number: Use the exact version specified, for example, "14.37.32822".
- Latest: Use the newest installed version.
- Preview: Use the newest installed preview version.

## More Information

Follow these links for information about:

- [Windows Platform](setting-up-your-production-pipeline/unreal-build-system/unreal-build-tool/build-configuration/#windowsplatform) section of [Build Configuration](setting-up-your-production-pipeline/unreal-build-system/unreal-build-tool/build-configuration)
- [Command-Line Arguments](commandline-arguments-in-unreal-engine.md)
- [Engine Configuration Files](configuration-files-in-unreal-engine.md)
