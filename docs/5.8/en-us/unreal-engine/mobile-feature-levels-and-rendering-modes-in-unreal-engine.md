# Feature Levels and Rendering Modes

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mobile-feature-levels-and-rendering-modes-in-unreal-engine

> Application Version: 5.8

Guide to the Mobile Renderer's modes and feature levels

> [!NOTE]
> This page is **depricated** and will be removed in a future update. See the following pages:
>
> - Information on the Mobile feature levels is available in the main landing page for [Mobile Rendering Features](sharing-and-releasing-projects\general-mobile-development\mobile-rendering-features).
> - Information about the Mobile Forward and Deferred shading modes is available in the [Mobile Shading Modes](sharing-and-releasing-projects\general-mobile-development\mobile-rendering-features\mobile-shading-modes) page.
> - Detailed information about the Mobile Deferred shading mode is available in the [Mobile Deferred Shading](sharing-and-releasing-projects\general-mobile-development\mobile-rendering-features\mobile-deferred-shading\) page.
> - Information about the Desktop Renderer is available in the [Desktop Renderer on Mobile](sharing-and-releasing-projects\general-mobile-development\mobile-rendering-features\desktop-renderer-on-mobile\) page.

> [!NOTE]
> Some features on this page are Experimental or Beta features. Use caution when using these in your projects, and avoid shipping projects using Experimental features.

The **Unreal Engine (UE)** Mobile renderer provides a separate rendering path from the desktop and console renderer, optimized for mobile devices such as mobile phones and tablets. This renderer can be configured in a variety of ways to suit specific devices and applications. This page provides a reference for where those options are and how to configure them.

## Feature Levels

The basic **Feature Levels** for Mobile are as follows:

| Feature Level | Description |
| --- | --- |
| OpenGL ES 3.2 | The default feature level for Android devices. You can configure the material settings for this feature level in **Project Settings** > **Platforms** > **Android Material Quality - ES32**. |
| Android Vulkan | A high-end renderer available for some specific Android devices. For more information on how to use Vulkan in your projects and what GPUs support it, see our guide on the [Android Vulkan Mobile Renderer](sharing-and-releasing-projects/android/development-guides/VulkanMobileRenderer). |
| Metal 2.0 | The feature level used for iOS devices. You can configure material settings for this feature level in **Project Settings** > **Platforms** > **iOS Material Quality**. |

Support for advanced Mobile rendering features varies depending on which Feature Level your application is using. Refer to each feature's documentation in the [Mobile Rendering Features](sharing-and-releasing-projects/general-mobile-development/mobile-rendering-features) section for more information.

## Mobile HDR

The **Mobile High-Definition Rendering (HDR)** option is required to use a variety of high-end post-processes and rendering features.

## Using Deferred Shading

**Deferred shading** provides support for high-quality reflections, multiple dynamic lights, lit decals, and other advanced lighting features that are not normally available in the default forward rendering mode for Mobile.

![Reflections with mobile forward (old)](https://dev.epicgames.com/community/api/documentation/image/38a026b0-ab28-4495-ab96-8c807b14c3bf)

_Reflections with mobile forward (old)_

![Reflections with mobile deferred (new)](https://dev.epicgames.com/community/api/documentation/image/4808d6b5-70ef-47fa-a7b3-f810d5c49b91)

_Reflections with mobile deferred (new)_

To enable Deferred Shading, add the following CVar to your `DefaultEngine.ini`:

DefaultEngine.ini

```cpp
r.Mobile.ShadingPath=1
```

## Using the Desktop Renderer on Mobile (Experimental for Android, Beta for iOS)

Unreal Engine now provides forward and deferred desktop renders for iOS devices and Android devices using Vulkan. This functionality is currently Experimental for Vulkan, and Beta for iOS.

> [!NOTE]
> - The iOS implementation is considered Beta in terms of feature readiness.
> - The Android Vulkan implementation is considered Experimental.

![Image](https://dev.epicgames.com/community/api/documentation/image/9210a358-4efe-49ed-b1f0-5fbcc67d46e5)

*The Infiltrator Demo running on iPad Pro with the desktop forward renderer.*

To enable the desktop renderer for iOS, open your Project Settings, then navigate to **Platforms** > **iOS** > **Rendering** and enable **Metal Desktop Renderer**.

![Image](https://dev.epicgames.com/community/api/documentation/image/b07e1628-8e47-4c62-a925-6a441bde3115)

To enable the desktop renderer for Android Vulkan, navigate to **Platforms** > **Android** > **Build** and enable **Support Vulkan Desktop [Experimental]**.

You also need to set `r.Android.DisableVulkanSM5Support` to *0* to allow the use of SM5.

![Image](https://dev.epicgames.com/community/api/documentation/image/a18f5cf1-340c-4f0e-b93a-4c99301a915c)

You must restart the Unreal Editor for your changes to take effect. You can then configure forward and deferred rendering features the same way you would in a desktop application.

For more information about these rendering options, refer to the [Forward Shading Renderer guide](forward-shading-renderer-in-unreal-engine.md).
