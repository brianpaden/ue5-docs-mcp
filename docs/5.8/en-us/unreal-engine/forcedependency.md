# ForceDependency

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/ForceDependency

> Application Version: 5.8

### Description

ForceDependency (v1)

Force an evaluation dependency between two values

Input(s) :
Value - Evaluating Value will force an evaluation of DependentValue
DependentValue - Evaluating Value will force an evaluation of DependentValue

Output(s):
Value [Passthrough] - Evaluating Value will force an evaluation of DependentValue

### Information

|  |  |
| --- | --- |
| Module | [DataflowCore](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore?application_version=5.8) |
| Category | FlowControl |
| Type | [FDataflowForceDependencyNode](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowForceDependencyNode?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| DependentValue | Evaluating Value will force an evaluation of DependentValue | [FDataflowAnyType](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowAnyType?application_version=5.8) | () |
| Value | Evaluating Value will force an evaluation of DependentValue | [FDataflowAnyType](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowAnyType?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | Evaluating Value will force an evaluation of DependentValue | [FDataflowAnyType](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowAnyType?application_version=5.8) |  |
