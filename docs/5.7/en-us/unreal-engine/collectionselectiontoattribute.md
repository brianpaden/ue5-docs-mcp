# CollectionSelectionToAttribute

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/CollectionSelectionToAttribute

> Application Version: 5.8

### Description

CollectionSelectionToAttribute (v1)

Creates specified attribute on the incoming selection's group and sets specified value to selected elements,
the nonselected elements will be set to default valu.
If the attribute already exists then sets specified value to selected elements.

Input(s) :
Collection [Intrinsic] - GeometryCollection input
Selection [Intrinsic] - Selection input. The type of this selection defines the group where the data will be stored
Attribute - Attribute for storing the selection
DefaultValue - Attribute default value
Value - Attribute value

Output(s):
Collection [Passthrough] - GeometryCollection input
Attribute [Passthrough] - Attribute for storing the selection

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Selection |
| Type | [FCollectionSelectionToAttributeDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FCollectionSelectionToAttributeD-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| AttributeType | Attribute type for storing the selection if not already in the collection | [ESelectionToAttributeTypeFlags](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/ESelectionToAttributeTypeFlags?application_version=5.8) | Int |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | GeometryCollection input | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| Selection | Selection input. The type of this selection defines the group where the data will be stored | [FDataflowSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowSelectionTypes?application_version=5.8) | (Value=()) |
| Attribute | Attribute for storing the selection | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) | Dummy |
| DefaultValue | Attribute default value | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) | 0 |
| Value | Attribute value | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) | 1 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | GeometryCollection input | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| Attribute | Attribute for storing the selection | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
