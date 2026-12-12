# MaterialInterfaceTextureOverride

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MaterialInterfaceTextureOverride

> Application Version: 5.8

### Description

MaterialInterfaceTextureOverride (v1)
Experimental

Duplicate the given material and replace the target texture with the override texture on the newly-created material

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Materials |
| Tags | Material Texture Override |
| Type | [FMaterialInterfaceTextureOverrideDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FMaterialInterfaceTextureOverrid-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Material |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UMaterialInterface](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UMaterialInterface?application_version=5.8)> | None |
| TargetTexture |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UTexture2D](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UTexture2D?application_version=5.8)> | None |
| OverrideTexture |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UTexture2D](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UTexture2D?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Material |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UMaterialInterface](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UMaterialInterface?application_version=5.8)> |  |
