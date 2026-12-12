# Find Items with multiple Tags

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/FindItemswithmultipleTags

> Application Version: 5.8

### Description

Returns all items with a specific set of tags

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Hierarchy |
| Tags | MetadataExists,HasKey,SupportsMetadata |
| Type | [FRigUnit\_FindItemsWithMetadataTagArray](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_FindItemsWithMetadataTa-_1?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Tags | The tags to find | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8)> | () |
| NameSpace | Defines in which namespace the metadata will be looked up | [Rig Meta Data Name Space](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/ERigMetaDataNameSpace?application_version=5.8) | Self |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Items | The items containing the metadata | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> |  |
