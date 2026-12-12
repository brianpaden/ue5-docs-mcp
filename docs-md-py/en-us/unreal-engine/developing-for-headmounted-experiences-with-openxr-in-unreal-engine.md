# Developing for Head-Mounted Experiences with OpenXR

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/developing-for-headmounted-experiences-with-openxr-in-unreal-engine

> Application Version: 5.8

[OpenXR](https://www.khronos.org/openxr) is a royalty-free, open standard that provides high-performance access to XR platforms and devices. Epic Games is one of the founding members of the OpenXR Working Group, along with the Khronos Group and industry partners. This multi-company group is working to solve XR fragmentation with a cross-platform standard.

With OpenXR, you can create an immersive experience in Unreal Engine that can run on any system that supports the OpenXR APIs. Currently, OpenXR in Unreal Engine only supports head-mounted devices. To develop XR projects for handheld devices, refer to [Developing for Handheld Augmented Reality Experiences](https://dev.epicgames.com/documentation/unreal-engine/developing-for-handheld-augmented-reality-experiences-in-unreal-engine?application_version=5.8).

![The openxr logo](https://dev.epicgames.com/community/api/documentation/image/9bf935d3-6fed-491b-bd22-e4abe9df048a)

_OpenXR and the OpenXR logo are trademarks of the Khronos Group Inc._

This page contains links to documentation about the devices supported by OpenXR and how to develop for head-mounted devices with OpenXR in Unreal Engine.

## OpenXR Runtimes

Each platform has an OpenXR runtime, which is the implementation of the OpenXR APIs for that platform. This page describes all the supported OpenXR runtimes and how to set up your projects to work with them.

- [Related Document](en-us/unreal-engine/openxr-prerequisites-in-unreal-engine.md)

### Plugin Priority

Your Unreal Engine project can ship with the following plugins enabled: OpenXR, Oculus, SteamVR, and Windows Mixed Reality. When you launch your app, the list of plugins is checked in order of the plugin's priority from highest to lowest. The first plugin in the list, whose runtime the app can connect to, is selected.

The following is the current order of plugin priority in Unreal Engine, from highest to lowest:

- Oculus
- OpenXR
- Windows Mixed Reality
- SteamVR

## Extending OpenXR in Unreal Engine

The OpenXR plugin in Unreal Engine supports extension plugins so you can add functionality to OpenXR without relying on engine releases. There are OpenXR extension plugins included in the engine release.

The plugins currently available in Unreal Engine to extend the OpenXR plugin include:

- OpenXRHandTracking
- OpenXREyeTracker
- XRVisualization
- OpenXRMsftHandInteraction
- HP Motion Controller
- OpenXRViveTracker
- XRScribe

You can also install extension plugins from [Fab](https://www.fab.com/) or make your own.

## Supported Platforms

Unreal Engine 5 supports OpenXR devices on Windows and Android.
For device specific features provided through [OpenXR Vendor Extensions](https://registry.khronos.org/OpenXR/specs/1.0/extprocess.html), device vendors are responsible for development and support. You can find vendor plugins for XR devices on Fab.

### Internally validated devices using the native OpenXR Plugin

- Meta Quest 2/3 (PC and Android)
- HTC Vive
- Valve Index

### Externally validated devices

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Epic does not guarantee or provide support for device specific features using the following platforms.",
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

- [Meta Quest](https://developers.meta.com/horizon/downloads/package/unreal-engine-5-integration/)
- [Windows Mixed Reality](https://www.fab.com/listings/8c00dec5-60fa-4b23-b861-98ee885419ce)
- [Varjo](https://www.fab.com/listings/aac38f51-491b-4b92-95bf-8ce04311a2ff)
- [Pico](https://www.fab.com/listings/a7eb0f28-d7f1-4b30-8d2d-49d12eeb1d62)
- [Magic Leap](https://developer-docs.magicleap.cloud/docs/guides/unreal/unreal-overview/)
