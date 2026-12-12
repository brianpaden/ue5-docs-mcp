# Lumen on Mobile

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-lumen-global-illumination-on-mobile-in-unreal-engine

> Application Version: 5.8

Experimental support for [Lumen](building-virtual-worlds/lighting-and-shadows/global-illumination/lumen) is available for Unreal Engine 5.4 and newer on high-end Android mobile devices. This page provides:

- Compatibility information for Lumen on mobile devices and renderers.
- Instructions for how to enable Lumen for mobile devices.
- Limitations and known issues.

## Compatibility

Lumen is available for high-end devices compatible with Android Vulkan Shader Model 5 (SM5) running the desktop renderer. This includes support both with and without hardware ray tracing.

The desktop renderer for Android is not enabled by default when you create a new project. However, after you enable the desktop renderer, enabling Lumen for your project makes it available on devices using the following device profiles:

- `Android_Vulkan_SM5` `Android_Adreno_Vulkan_SM5` `Android_Mali_Vulkan_SM5` `Android_Xclipse_Vulkan_SM5`

The following devices currently use the needed Vulkan SM5 device profiles:

- Samsung Xclipse (9xx)
- Adreno (7xx)
- Mali (G7xx)

Lumen currently does not work on iOS/tvOS/iPadOS devices.

## How to Enable Lumen on Mobile Devices

To enable Lumen on mobile devices, follow these steps:

1. Enable the desktop renderer and SM5 support for mobile. See the Desktop Renderer section in [Feature Levels and Rendering Modes](https://dev.epicgames.com/documentation/unreal-engine/mobile-feature-levels-and-rendering-modes-in-unreal-engine?application_version=5.8) for detailed instructions.
2. Enable Lumen as you would in a desktop application. See [Lumen Global Illumination](building-virtual-worlds\lighting-and-shadows\global-illumination\lumen) for detailed instructions.

This enables the `Android_Vulkan_SM5` device profiles, which automatically apply to the device types listed in the Compatibility section above. If your device falls under one of these profiles, you do not need to follow any additional steps after you enable Lumen. If you need to add support to a device or device family that doesn't normally have it enabled, see the sections below.

### Apply Existing Lumen-Compatible Profiles to a New Device

To use one of the existing profiles that supports the desktop renderer and Lumen, open your `DeviceProfiles.ini` file and add a `MatchProfile` line that specifies that devices meeting your criteria should use the SM5 profile of your choice. See the Compatibility section above for a list of the existing SM5 profiles.

The following example is the `MatchProfile` line that applies the `Android_Adreno_Vulkan_SM5` profile to Adreno 7xx devices.

Engine/Config/BaseDeviceProfiles.ini

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "; Enable SM5 on Adreno 7xx when SM5 is enabled\n\n+MatchProfile=(Profile=&quot;Android_Adreno_Vulkan_SM5&quot;,Match=((SourceType=SRC_GpuFamily,CompareType=CMP_Regex,MatchString=&quot;Adreno \\\\(TM\\\\) 7[0-9][0-9]&quot;),(SourceType=SRC_AndroidVersion, CompareType=CMP_Regex,MatchString=&quot;([0-9]+).*&quot;),(SourceType=SRC_PreviousRegexMatch,CompareType=CMP_GreaterEqual,MatchString=&quot;10&quot;),(SourceType=SRC_SM5Available,CompareType=CMP_Equal,MatchString=&quot;true&quot;)))",
  "lines_of_code": 3,
  "id": 185496,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODU0OTYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzo1NyswMDowMCJ9--dc93f6d709d2e0b4725a0efdadbd18307fd629b8b496c1b83de675dbab8bd25b",
  "settings": {
    "is_hidden": false
  }
}
```

See [Customizing Android Device Profiles](sharing-and-releasing-projects\android\packaging-and-publishing\CustomizingDeviceProfiles) for more information on matching device profiles.

### Create a New Lumen-Compatible Device Profile

You can create a new device profile that supports Lumen in your `DeviceProfiles.ini`.

In Android, this means you need to enable both Vulkan and SM5 support. While you can create a device profile from scratch, you can also extend the `Android_Vulkan_SM5` device profile by setting it as the `BaseProfileName` for a new profile.

The following is the `Android_Vulkan_SM5` device profile:

Engine/Config/BaseDeviceProfiles.ini

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "[Android_Vulkan_SM5 DeviceProfile]\n\tDeviceType=Android\n\tBaseProfileName=Android\n\t+CVars=sg.ViewDistanceQuality=2\n\t+CVars=sg.AntiAliasingQuality=1\n\t+CVars=sg.ShadowQuality=2\n\t+CVars=sg.GlobalIlluminationQuality=2\n\t+CVars=sg.ReflectionQuality=2\n\t+CVars=sg.PostProcessQuality=2\n\t+CVars=sg.TextureQuality=2\n",
  "lines_of_code": 37,
  "id": 185497,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODU0OTcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzo1NyswMDowMCJ9--ca7db83576420e808b16ebc8bf2d1e04695d00776bdd9be9f0e836a40ea36e20",
  "settings": {
    "is_hidden": false
  }
}
```

The most important parameters from this profile are as follows:

- `r.Android.DisableVulkanSupport`: Turning this setting off enables Vulkan support.
- `r.Android.DisableVulkanSM5Support`: Turning this setting off enables Vulkan SM5 device profiles.
- `r.DistanceFields`: Enables Distance Field Shadows, which are needed for software ray tracing in Lumen.
- `r.RayTracing.RequireSM6`: Turning this setting off allows ray tracing on non-SM6 devices, which is needed for hardware ray tracing in Lumen.

For more information on how to configure device profiles, see [Customizing Android Device Profiles](sharing-and-releasing-projects\android\packaging-and-publishing\CustomizingDeviceProfiles).

## Limitations and Known Issues

The desktop renderer on mobile devices incurs a significant performance cost compared to mobile forward or deferred rendering. Using Lumen as well compounds the performance cost further. Because this support is experimental, we do not recommend shipping projects with it yet, but if you want to test it and profile it in your project, we appreciate any feedback you provide!
