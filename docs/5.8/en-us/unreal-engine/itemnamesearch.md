# Item Name Search

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/itemnamesearch

> Application Version: 5.8

Creates an item array based on a name search. The name search is case sensitive.

### Description

Creates an item array based on a name search.
The name search is case sensitive.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Items |
| Tags | Bone,Joint,Collection,Filter |
| Type | [FRigUnit\_CollectionNameSearchArray](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_CollectionNameSearchArr-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PartialName | The partial name to look for | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| TypeToSearch | The type of elements to look for | [Rig Element Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/ERigElementType?application_version=5.8) | All |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Items | The resulting array of elements matching the filters | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> |  |
