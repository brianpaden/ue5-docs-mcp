# Chop

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/Chop

> Application Version: 5.8

### Description

Returns the left or right most characters from the name chopping the given number of characters from the start or the end
Returns the left or right most characters from the string chopping the given number of characters from the start or the end

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Core |
| Tags | Chop,Truncate,-,Remove,Subtract,Split |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Name | The input name to chop | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8)   [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) | None |
| Count | Number of characters to remove from left or right | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 1 |
| FromEnd | if set to true the characters will be removed from the end | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Remainder | the part of the name without the chopped characters | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8)   [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
| Chopped | the part of the name that has been chopped off | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8)   [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
