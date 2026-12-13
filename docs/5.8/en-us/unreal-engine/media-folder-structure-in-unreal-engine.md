# Media Folder Structure

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/media-folder-structure-in-unreal-engine

> Application Version: 5.8

A reference guide for organizing your In-Camera VFX project's Media files in the Content Browser.

![The recommended Media folder structure in the Content Browser](https://dev.epicgames.com/community/api/documentation/image/15f1714a-458e-468b-9c0f-3fadc187273f)

The **Media** folder includes all the files associated with using media in your production. Some of the files in this section will be automatically populated at the Root level of the Content Browser by the [Media Framework](media-framework-in-unreal-engine.md) plugin. The folders here are used in the background by the Media Profiles, but you should almost never have reason to work with them directly.

- Bundles - Auto populated at the Content Root level by the Media Framework plugin.
- Proxies - Auto populated at the Content Root level by the Media Framework plugin.
- MediaOutputs
- MediaProfiles MPR\_(Description1) MPR\_(Description2)
- MediaSources - All Actors related to media content, with separate folders for each Media Source.

![A diagram of the recommended Media folder structure](https://dev.epicgames.com/community/api/documentation/image/ed483045-5d96-4716-892d-86eb16307cc7)

_A diagram showing the recommended Media folder structure for your project in the Content Browser._
