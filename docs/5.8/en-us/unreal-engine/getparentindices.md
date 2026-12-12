# Get Parent Indices

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetParentIndices

> Application Version: 5.8

### Description

Returns an array of relative parent indices for each item. Several options here
a) If an item has multiple parents the major parent (based on the weights) will be returned.
b) If an item has a parent that's not part of the collection INDEX\_NONE will be returned.
c) If an item has a parent that's not part of the collection, but a grand parent is we'll use that index instead.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Items |
| Tags | Collection,Array |
| Type | [FRigUnit\_CollectionGetParentIndicesItemArray](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_CollectionGetParentIndi-_1?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Items | The input array of items to retrieve the parent indices for | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ParentIndices | The resulting array of parent indices | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> |  |
