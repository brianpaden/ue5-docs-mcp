# MakeNumericArray

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MakeNumericArray

> Application Version: 5.8

### Description

MakeNumericArray (v1)

Make an array of any numeric type

Input(s) :
NumElements - Number of elements of the array
DefaultValue - Default value for output, whichever value doesn't get set in the output array by the generator will have the default value
Generator - Generator input

Output(s):
Array - Output float array

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Math |
| Tags | int float double numbers create |
| Type | [FMakeNumericArrayDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FMakeNumericArrayDataflowNode?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| NumElements | Number of elements of the array | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 1 |
| DefaultValue | Default value for output, whichever value doesn't get set in the output array by the generator will have the default value | [FDataflowNumericTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowNumericTypes?application_version=5.8) | (Value=0.000000) |
| Generator | Generator input | [FDataflowValueGenerator](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowValueGenerator?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Array | Output float array | [FDataflowNumericArrayTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowNumericArrayTypes?application_version=5.8) |  |
