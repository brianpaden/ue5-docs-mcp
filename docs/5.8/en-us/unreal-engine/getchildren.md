# Get Children

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetChildren

> Application Version: 5.8

### Description

Creates an item array based on the direct or recursive children
of a provided parent item. Returns an empty array for an invalid parent item.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Hierarchy |
| Tags | Bone,Joint,Collection,Filter,Parent |
| Type | [FRigUnit\_CollectionChildrenArray](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_CollectionChildrenArray?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Parent | The parent to search the children for | [Rig Element Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8) | (Type=Bone,Name="") |
| bIncludeParent | If True the parent will be included in the list of results | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| bRecursive | If True children of children will be included | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| bDefaultChildren | When true, it will return all children, regardless of whether the parent is active or not. When false, will return only the children which are influenced by this parent | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| TypeToSearch | The type of children to look for | [Rig Element Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/ERigElementType?application_version=5.8) | All |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Items | The resulting array of children | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> |  |
