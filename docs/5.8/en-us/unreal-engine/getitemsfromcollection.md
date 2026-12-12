# Get Items from Collection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetItemsfromCollection

> Application Version: 5.8

### Description

Returns an array of items provided a collection

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Items|Collections |
| Tags | Collection,Array |
| Type | [FRigUnit\_CollectionGetItems](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_CollectionGetItems?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | The input collection to retrieve the items from | [Rig Element Key Collection](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKeyCollection?application_version=5.8) | (Keys=) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Items | The resulting items in the collection | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> |  |
