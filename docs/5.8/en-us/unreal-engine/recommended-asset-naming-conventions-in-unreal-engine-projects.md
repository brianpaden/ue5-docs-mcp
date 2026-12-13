# Recommended Asset Naming Conventions

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/recommended-asset-naming-conventions-in-unreal-engine-projects

> Application Version: 5.8

A recommended naming convention to help organize your Assets.

As you develop projects in **Unreal Engine (UE)**, the list of **Assets** in your **Content Browser** will expand. This runs the risk of creating redundant variations of assets you're experimenting with, or introducing ambiguity with overly similar names. For example, it is possible for you to have a folder named "Soldier" with a Blueprint, a texture, and a model that all have the name "Soldier" in them, but no clear way to tell which is which in a simple list.

For large projects, we recommend you establish a common naming convention for individual Assets early in development. This will make it easier for you and your team to locate files and prevent potential conflicts or ambiguity. The naming convention described below reflects how Epic Games names Assets in sample projects, such as the [In-Camera VFX Production Test](incamera-vfx-production-test-sample-project-for-unreal-engine.md).

```
		[AssetTypePrefix]_[AssetName]_[Descriptor]_[OptionalVariantLetterOrNumber]
```

* `AssetTypePrefix` identifies the type of Asset, refer to the table below for details.
* `AssetName` is the Asset's name.
* `Descriptor` provides additional context for the Asset, to help identify how it is used. For example, whether a texture is a normal map or an opacity map.
* `OptionalVariantLetterOrNumber` is optionally used to differentiate between multiple versions or variations of an asset.

Consider using this naming convention for your own project's Assets, as it will provide multiple ways for your team to locate an Asset when searching the Content Browser.

> [!NOTE]
>
> This naming convention is only a recommendation to simplify setting up your project. Your requirements will always take precedence, and it is likely that you won't use all of these Asset types in your Project.

## Recommended Asset Prefixes

This list is not exhaustive, as new features can require new Asset types. If you are using an Asset type not listed, use the existing list as a guideline for your naming convention for that Asset.

| Asset | Prefix |
| --- | --- |
| General |  |
| [HDRI](https://dev.epicgames.com/documentation/404) | HDR\_ |
| [Material](unreal-engine-materials.md) | M\_ |
| [Material Instance](instanced-materials-in-unreal-engine.md) | MI\_ |
| [Physics Asset](physics-asset-editor-in-unreal-engine.md) | PHYS\_ |
| [Physics Material](physical-materials-in-unreal-engine.md) | PM\_ |
| [Post Process Material](post-process-materials-in-unreal-engine.md) | PPM\_ |
| [Skeletal Mesh](skeletal-mesh-assets-in-unreal-engine.md) | SK\_ |
| [Static Mesh](static-meshes.md) | SM\_ |
| [Texture](textures-in-unreal-engine.md) | T\_ |
| [OCIO Profile](color-management-with-opencolorio-in-unreal-engine.md) | OCIO\_ |
| [Blueprints](blueprints-visual-scripting-in-unreal-engine.md) |  |
| Actor Component | AC\_ |
| Animation Blueprint | ABP\_ |
| Blueprint Interface | BI\_ |
| Blueprint | BP\_ |
| Curve Table | CT\_ |
| Data Table | DT\_ |
| Enum | E\_ |
| Structure | F\_ |
| Widget Blueprint | WBP\_ |
| [Particle Effects](creating-visual-effects-in-niagara-for-unreal-engine.md) |  |
| Niagara Emitter | FXE\_ |
| Niagara System | FXS\_ |
| Niagara Function | FXF\_ |
| [Skeletal Mesh Animations](skeletal-mesh-animation-system-in-unreal-engine.md) |  |
| Rig | Rig\_ |
| Skeleton | SKEL\_ |
| Montages | AM\_ |
| Animation Sequence | AS\_ |
| Blend Space | BS\_ |
| [ICVFX](incamera-vfx-in-unreal-engine.md) |  |
| NDisplay Configuration | NDC\_ |
| [Animation](cinematics-and-movie-making-in-unreal-engine.md) |  |
| Level Sequence | LS\_ |
| Sequencer Edits | EDIT\_ |
| [Media](media-framework-in-unreal-engine.md) |  |
| Media Source | MS\_ |
| Media Output | MO\_ |
| Media Player | MP\_ |
| Media Profile | MPR\_ |
| Other |  |
| [Level Snapshots](level-snapshots-in-unreal-engine.md) | SNAP\_ |
| [Remote Control Preset](remote-control-for-unreal-engine.md) | RCP\_ |
