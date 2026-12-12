# Developing for Oculus

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/developing-for-oculus-in-unreal-engine

> Application Version: 5.8

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The OculusVR plugin was deprecated in Unreal Engine 5.1. You should use the OpenXR plugin instead.",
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

[Oculus](https://www.oculus.com/) is a [head-mounted virtual reality](https://dev.epicgames.com/documentation/unreal-engine/developing-for-headmounted-experiences-with-openxr-in-unreal-engine?application_version=5.8) platform from [Meta](https://about.facebook.com/meta/) that is supported in Unreal Engine. This page describes how Oculus is supported in Unreal Engine, and how to set up your environment to develop with Oculus. Refer to [Supported XR Devices](sharing-and-releasing-projects/xr-development/supported-xr-platforms) for the full list of which Oculus devices Unreal Engine supports.

Currently, you can develop for Oculus devices with either the **OpenXR** plugin or the **Oculus VR** plugin:

- When you develop with the OpenXR plugin, your application can run on any device that supports the OpenXR APIs.
- When you develop with the Oculus VR plugin, your application can use Oculus-specific features that aren't currently included in the **Oculus OpenXR** extension plugin.

Refer to the [Developing with OpenXR APIs](https://dev.epicgames.com/documentation/unreal-engine/developing-for-oculus-in-unreal-engine?application_version=5.8) and [Developing with Oculus APIs](https://dev.epicgames.com/documentation/unreal-engine/developing-for-oculus-in-unreal-engine?application_version=5.8) sections below for more details.

## Developing with OpenXR APIs

To develop for Oculus using OpenXR in Unreal Engine you must set up the following:

- Updated hardware and software. Refer to [Oculus' System and Hardware Requirements](https://developer.oculus.com/documentation/mobilesdk/latest/concepts/mobile-reqs#mobile-reqs)
- [Oculus app](https://www.oculus.com/setup/)
- Oculus Runtime v33.0 or later
- [OpenXR Runtime for Oculus](https://dev.epicgames.com/documentation/unreal-engine/openxr-prerequisites-in-unreal-engine?application_version=5.8)
- **OpenXR** plugin enabled in your project
- (Oculus Quest only) **Oculus OpenXR** plugin enabled in your project

Once you're set up for developing with OpenXR, you can use the OpenXR APIs to develop for not only Oculus devices but any device that supports the OpenXR APIs. Refer to [Developing for Head-Mounted Experiences with OpenXR](https://dev.epicgames.com/documentation/unreal-engine/developing-for-headmounted-experiences-with-openxr-in-unreal-engine?application_version=5.8) for more details.

## Developing with Oculus APIs

To develop for Oculus using the Oculus-specific APIs in Unreal Engine you must set up the following:

- Updated hardware and software. Refer to [Oculus' System and Hardware Requirements](https://developer.oculus.com/documentation/mobilesdk/latest/concepts/mobile-reqs#mobile-reqs)
- [Oculus app](https://www.oculus.com/setup/)
- Oculus Runtime v33.0 or later
- **Oculus VR** plugin enabled in your project

Once you're set up for developing with the Oculus VR plugin, you can use Oculus-specific features that aren't available in the OpenXR APIs yet. The following features are currently available only in the Oculus VR plugin for Oculus devices:

- [Hand tracking with Oculus Quest](https://dev.epicgames.com/documentation/unreal-engine/making-interactive-xr-experiences-in-unreal-engine?application_version=5.8)
- [Fixed Foveated Rendering](https://dev.epicgames.com/documentation/unreal-engine/xr-performance-features-in-unreal-engine?application_version=5.8#variable-rate-shading-and-fixed-foveated-rendering)

## Getting Started with Development

After setting up your project with the **OpenXR** or **Oculus VR** plugins, follow these guides to get started developing for Oculus devices.

- [Related Document](en-us/unreal-engine/getting-started-with-xr-development-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/making-interactive-xr-experiences-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/design-user-interfaces-for-xr-experiences-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/xr-performance-and-profiling-in-unreal-engine.md)

## Auto Instancing on Oculus

A **draw call** is the RHI command to draw an object. **Auto-Instancing** is a feature that automatically combines multiple draw calls into one instanced draw call. An **instanced draw call** is a way for the graphics API to draw multiple instances of similar objects that have varying attributes. These can be any attributes that relate to the rendering of a mesh: position, orientation, color, and so on. This page contains more details about auto-instancing on Oculus Quest.

- [Related Document](en-us/unreal-engine/auto-instancing-on-oculus-in-unreal-engine.md)

## Troubleshooting and Profiling

The following guides show how to profile your XR application and what to consider when you need to improve performance.

- [XR Performance and Profiling in Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/xr-performance-and-profiling-in-unreal-engine?application_version=5.8)
- [Testing and Optimizing Your Content in Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/testing-and-optimizing-your-content?application_version=5.8)
- Oculus's page on [Optimization Tools](https://developer.oculus.com/documentation/unreal/ts-book-tools)

If you experience issues with your Oculus headset, visit the [Oculus Support Center](https://support.oculus.com/) for troubleshooting help.
