# Creating Gameplay in Unreal Engine

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-gameplay-in-unreal-engine-for-unity-developers

> Application Version: 5.8

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This page explains Unreal Engine (UE) gameplay programming concepts for Unity users. The explanations below assume you are familiar with Unity C# and want to learn UE C++ and Blueprint.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

The examples below cover some common gameplay programming use cases in Unity C# and how to implement the same functionality in UE.

## Instantiating GameObject / Spawning Actor

In Unity, you use the `Instantiate` function to create new instances of objects. This function takes any `UnityEngine.Object` type (GameObject, MonoBehaviour, etc.), and makes a copy of it.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "public GameObject EnemyPrefab;\npublic Vector3 SpawnPosition;\npublic Quaternion SpawnRotation;\n\nvoid Start()\n{\n\tGameObject NewGO = (GameObject)Instantiate(EnemyPrefab, SpawnPosition, SpawnRotation);\n\tNewGO.name = &quot;MyNewGameObject&quot;;\n}",
  "lines_of_code": 9,
  "id": 35986,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNTk4NiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--4c34bed326c6606e410a1dc11b2a8aafa13accd1d3d21801395c9bf69aa01caf",
  "settings": {
    "is_hidden": false
  }
}
```

UE has two different functions to instantiate objects:

- `NewObject` creates new `UObject` types.
- `SpawnActor` spawns `AActor` types.

### UObjects and NewObject

Subclassing `UObject` in UE is similar to subclassing `ScriptableObject` in Unity. These are useful for gameplay classes that do not need to spawn into the world or have attached components as Actors do.

In Unity, if you created a subclass of `ScriptableObject`, you can instantiate it like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "MyScriptableObject NewSO = ScriptableObject.CreateInstance&lt;MyScriptableObject&gt;();",
  "lines_of_code": 1,
  "id": 35987,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNTk4NywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--3b708849240edb3964048648016d2373d61f6766ac1957edaad74e348f434840",
  "settings": {
    "is_hidden": false
  }
}
```

In UE, if you create a subclass of `UObject`, you can instantiate it like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UMyObject* NewObj = NewObject&lt;UMyObject&gt;();",
  "lines_of_code": 1,
  "id": 35988,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNTk4OCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--1941849deff14d8c241d511cbb6a5e5a4703a619775b8eb80f34f98e95faae6f",
  "settings": {
    "is_hidden": false
  }
}
```

### AActors and SpawnActor

You can spawn Actors using the `SpawnActor` method on a World (`UWorld` in C++) object. Some UObjects and all Actors provide a `GetWorld` method to get the World object.

In the example below, we use those methods with an existing Actor's spawn parameters to emulate the functionality of Unity's `Instantiate` method.

#### Example

Below is the example AActor subclass, `AMyActor`. The default constructor initializes the `int32` and `USphereComponent*`.

Note the use of the `CreateDefaultSubobject` function. This function creates Components and assigns default properties to them. Sub-objects created with this function act as a default template, so you can modify them in a subclass or Blueprint.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UCLASS()\nclass AMyActor : public AActor\n{\n\tGENERATED_BODY()\n\n\tUPROPERTY()\n\tint32 MyIntProp;\n\n\tUPROPERTY()\n\tUSphereComponent* MyCollisionComp;\n",
  "lines_of_code": 20,
  "id": 35989,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNTk4OSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--a65fcaea559cac23c5afa5042fcab9a7db2c5348a4ab27a1a8dfd3af92b8a9e2",
  "settings": {
    "is_hidden": false
  }
}
```

This creates a clone of a `AMyActor`, including all member variables, UPROPERTYs, and Components.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "AMyActor* CreateCloneOfMyActor(AMyActor* ExistingActor, FVector SpawnLocation, FRotator SpawnRotation)\n{\n\tUWorld* World = ExistingActor-&gt;GetWorld();\n\tFActorSpawnParameters SpawnParams;\n\tSpawnParams.Template = ExistingActor;\n\tWorld-&gt;SpawnActor&lt;AMyActor&gt;(ExistingActor-&gt;GetClass(), SpawnLocation, SpawnRotation, SpawnParams);\n}",
  "lines_of_code": 7,
  "id": 35990,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNTk5MCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--000afb60b364c02fbf1ef82c1571779a45aa6049a037ddadb1c94fdf7e437a51",
  "settings": {
    "is_hidden": false
  }
}
```

## Casting from One Type to Another

In this case, we get a component we know we have, then cast it to a specific type and conditionally do something.

#### Unity

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "Collider collider = gameObject.GetComponent&lt;Collider&gt;;\nSphereCollider sphereCollider = collider as SphereCollider;\nif (sphereCollider != null)\n{\n\t\t// ...\n}",
  "lines_of_code": 6,
  "id": 35991,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNTk5MSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--2358eab856bbcd862bde5d12f9c9a22bf022d3cced7bb04396234b07ca9dd89f",
  "settings": {
    "is_hidden": false
  }
}
```

#### UE C++

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UPrimitiveComponent* Primitive = MyActor-&gt;GetComponentByClass(UPrimitiveComponent::StaticClass());\nUSphereComponent* SphereCollider = Cast&lt;USphereComponent&gt;(Primitive);\nif (SphereCollider != nullptr)\n{\n\t\t// ...\n}",
  "lines_of_code": 6,
  "id": 35992,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNTk5MiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--afa5197d75094bbef3ebe35f9a4451a50fd6a6bc4f83718e8749228d79877805",
  "settings": {
    "is_hidden": false
  }
}
```

#### Blueprint

You can cast in Blueprint by using a **Cast to** node. For more detailed information, see [Casting Quick Start Guide](https://dev.epicgames.com/documentation/unreal-engine/casting-quick-start-guide-in-unreal-engine?application_version=5.8).

## Destroying GameObject / Actor

| **Unity C#** | **UE C++** | **Blueprint** ![Image](https://dev.epicgames.com/community/api/documentation/image/fb7488ae-917d-4d70-815c-670b453f3aa1) |
| --- | --- | --- |

## Destroying GameObject / Actor (with 1-Second Delay)

| **Unity C#** | **UE C++** | **Blueprint** ![Image](https://dev.epicgames.com/community/api/documentation/image/01009987-7e14-4e3c-aeb8-9b7b6440cd81) |
| --- | --- | --- |

## Disabling GameObjects / Actors

| **Unity C#** | **UE C++** | **Blueprint** ![Image](https://dev.epicgames.com/community/api/documentation/image/689707f7-b239-4c44-b508-176cc366d5ba) |
| --- | --- | --- |

## Accessing the GameObject / Actor from a Component

| **Unity C#** | **UE C++** | **Blueprint** ![Image](https://dev.epicgames.com/community/api/documentation/image/71a31ef3-bbac-4c45-a80c-47e6dd51d0da) |
| --- | --- | --- |

## Accessing a Component from the GameObject / Actor

#### Unity

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "MyComponent MyComp = gameObject.GetComponent&lt;MyComponent&gt;();",
  "lines_of_code": 1,
  "id": 36001,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAwMSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--b11352237492dd30f1a5a583359617d03c47f91451dac077002540afa9b00a66",
  "settings": {
    "is_hidden": false
  }
}
```

#### UE C++

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UMyComponent* MyComp = MyActor-&gt;FindComponentByClass&lt;UMyComponent&gt;();",
  "lines_of_code": 1,
  "id": 36002,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAwMiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--da72f2783a13ee8557c2ebfb10b60171280ec1d88b312834d48c1c97c7ebf5f5",
  "settings": {
    "is_hidden": false
  }
}
```

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/c5db4405-f52e-4d87-ac7c-042b50f408b7)

## Finding GameObjects / Actors

#### Unity

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "// Find GameObject by name\nGameObject MyGO = GameObject.Find(&quot;MyNamedGameObject&quot;);\n\n// Find Objects by type\nMyComponent[] Components = Object.FindObjectsOfType(typeof(MyComponent)) as MyComponent[];\nforeach (MyComponent Component in Components)\n{\n\t\t// ...\n}\n\n",
  "lines_of_code": 16,
  "id": 36003,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAwMywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--f99f1ccac6c60ef319ea2388fbe7da49546b8d4fdb4ec2549d3c275e80a678b7",
  "settings": {
    "is_hidden": false
  }
}
```

#### UE C++

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Find UObjects by type\nfor (TObjectIterator&lt;UMyObject&gt; It; It; ++it)\n{\n\tUMyObject* MyObject = *It;\n\t// ...\n}\n\n// Find Actor by name (also works on UObjects)\nAActor* MyActor = FindObject&lt;AActor&gt;(nullptr, TEXT(&quot;MyNamedActor&quot;));\n\n",
  "lines_of_code": 26,
  "id": 36004,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAwNCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--3f7970fc032b751f1bc3375fe5ddf0c5c0b06b04bf0c3a7ad2ae7282e881b74c",
  "settings": {
    "is_hidden": false
  }
}
```

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/68b9a54e-e28e-493a-9752-459ccf84a1f8)

![Image](https://dev.epicgames.com/community/api/documentation/image/9b61fae8-2c7b-44ee-b8f4-177ec88d94b1)

## Adding Tags to GameObjects / Actors

#### Unity

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "MyGameObject.tag = &quot;MyTag&quot;;",
  "lines_of_code": 1,
  "id": 36005,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAwNSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--1e4c04bda533b98f5797ecc39494e28d3bd0229cc5fb387968ba4e79719b4d5b",
  "settings": {
    "is_hidden": false
  }
}
```

#### UE C++

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Actors can have multiple tags\nMyActor.Tags.AddUnique(TEXT(&quot;MyTag&quot;));",
  "lines_of_code": 2,
  "id": 36006,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAwNiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--72865bf82c4c92b47f16942c126ff52273cc730d22ab3f3265b831b646464c19",
  "settings": {
    "is_hidden": false
  }
}
```

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/26918efc-0d14-4aec-b8df-d9958cb268c3)

## Adding Tags to MonoBehaviours / ActorComponents

#### Unity

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "// This changes the tag on the GameObject it is attached to\nMyComponent.tag = &quot;MyTag&quot;;",
  "lines_of_code": 2,
  "id": 36007,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAwNywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--c7937a3e206ba8989f9cc7f66628545eafbe85fc1b5d4a79da42ca1dcc988522",
  "settings": {
    "is_hidden": false
  }
}
```

#### UE C++

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Components have their own array of tags\nMyComponent.ComponentTags.AddUnique(TEXT(&quot;MyTag&quot;));",
  "lines_of_code": 2,
  "id": 36008,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAwOCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--ce7991d2e32bcfcd90bcf30a025ff5c19affc13748b24aedc8c5984cf37efa23",
  "settings": {
    "is_hidden": false
  }
}
```

## Comparing Tags on GameObjects / Actors and MonoBehaviours / ActorComponents

#### Unity

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "if (MyGameObject.CompareTag(&quot;MyTag&quot;))\n{\n\t// ...\n}\n\n// Checks the tag on the GameObject it is attached to\nif (MyComponent.CompareTag(&quot;MyTag&quot;))\n{\n\t// ...\n}",
  "lines_of_code": 10,
  "id": 36009,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAwOSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--24b12942413a531b4d2e04b202afb4e7247e4f7a28d44d6769c093586acd5122",
  "settings": {
    "is_hidden": false
  }
}
```

#### UE C++

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Checks if an Actor has this tag\nif (MyActor-&gt;ActorHasTag(FName(TEXT(&quot;MyTag&quot;))))\n{\n\t// ...\n}",
  "lines_of_code": 5,
  "id": 36010,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAxMCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--2fb65db7a662b6e839c34352a0fa1485376a114a0932d26a971b29560ad425ed",
  "settings": {
    "is_hidden": false
  }
}
```

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/4384de8d-5bc9-4875-80df-4ff4d3911c1a)

#### UE C++

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Checks if an ActorComponent has this tag\nif (MyComponent-&gt;ComponentHasTag(FName(TEXT(&quot;MyTag&quot;))))\n{\n\t// ...\n}",
  "lines_of_code": 5,
  "id": 36011,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAxMSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--3e3b2577d20e79d029a0d44db114b88c0b2d64b91ef5c0c112f76a0af53c7ed2",
  "settings": {
    "is_hidden": false
  }
}
```

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/0c722b70-f411-4419-8998-660157690933)

## Physics: RigidBody vs. Primitive Component

In Unity, to give a GameObject physics characteristics, you attach a RigidBody component.

In UE, any Primitive Component (`UPrimitiveComponent` in C++) can represent a physical object. Some common Primitive Components are:

- Shape Components (`USphereComponent`, `UCapsuleComponent`, etc.)
- Static Mesh Components
- Skeletal Mesh Components

Unlike Unity, which separates the responsibilities of collision and visualizations into separate components, UE combines the concepts of "potentially physical" and "potentially visible" into a single Primitive Component. Any Component with geometry in the world that can be rendered or physically interacted with is a subclass of `UPrimitiveComponent`.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Collision Channels are the UE equivalent of layers in Unity. To learn more, refer to <a href=\"https://www.unrealengine.com/en-US/blog/collision-filtering\">Collision Filtering</a>.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### RayCast vs. RayTrace

#### Unity

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "GameObject FindGOCameraIsLookingAt()\n{\n\tVector3 Start = Camera.main.transform.position;\n\tVector3 Direction = Camera.main.transform.forward;\n\tfloat Distance = 100.0f;\n\tint LayerBitMask = 1 &lt;&lt; LayerMask.NameToLayer(&quot;Pawn&quot;);\n\n\tRaycastHit Hit;\n\tbool bHit = Physics.Raycast(Start, Direction, out Hit, Distance, LayerBitMask);\n\n",
  "lines_of_code": 17,
  "id": 36012,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAxMiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--efdb542c29e724c07a4f4d477b0cb94603509224d3b4f40c8a8155d4a98b101f",
  "settings": {
    "is_hidden": false
  }
}
```

#### UE C++

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "APawn* AMyPlayerController::FindPawnCameraIsLookingAt()\n{\n\t// You can use this to customize various properties about the trace\n\tFCollisionQueryParams Params;\n\t// Ignore the player&#39;s pawn\n\tParams.AddIgnoredActor(GetPawn());\n\n\t// The hit result gets populated by the line trace\n\tFHitResult Hit;\n\n",
  "lines_of_code": 23,
  "id": 36013,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAxMywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--4f30428bac3255832acafbd2fa9c22d900cbf3aef53eacc3d594a22de43e9a00",
  "settings": {
    "is_hidden": false
  }
}
```

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/c5c26aa0-10b0-4e48-8220-5c29bd8b5d11)

_Click the image for full size._

### Trigger Volumes

#### Unity

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "public class MyComponent : MonoBehaviour\n{\n\tvoid Start()\n\t{\n\t\tcollider.isTrigger = true;\n\t}\n\tvoid OnTriggerEnter(Collider Other)\n\t{\n\t\t// ...\n\t}\n",
  "lines_of_code": 15,
  "id": 36014,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAxNCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--5b0757c1b53bed8264ea8ca3252d74376bbdcaf5b26f959e0c4711abbf0b86bb",
  "settings": {
    "is_hidden": false
  }
}
```

#### UE C++

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UCLASS()\nclass AMyActor : public AActor\n{\n\tGENERATED_BODY()\n\n\t// My trigger component\n\tUPROPERTY()\n\tUPrimitiveComponent* Trigger;\n\n\tAMyActor()\n",
  "lines_of_code": 25,
  "id": 36015,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAxNSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--1e8064748e1e48fe5df595ca33ca460bdc1506477a96ebd4d6e8c75670c91e1a",
  "settings": {
    "is_hidden": false
  }
}
```

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/b9ddaf52-9b15-48d4-bc8b-3670d4e31452)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To learn more about setting up collision responses, see <a data-document-id=\"3229680\" href=\"https://dev.epicgames.com/documentation/unreal-engine/collision-in-unreal-engine?application_version=5.8\">Collision</a>.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### Kinematic Rigidbodies

#### Unity

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "public class MyComponent : MonoBehaviour\n{\n\tvoid Start()\n\t{\n\t\trigidbody.isKinematic = true;\n\t\trigidbody.velocity = transform.forward * 10.0f;\n\t}\n}",
  "lines_of_code": 8,
  "id": 36016,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAxNiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--c682202313dbaa617ca1c99348fb5b56cb8708fbe050379a1a5833c7a4898942",
  "settings": {
    "is_hidden": false
  }
}
```

#### UE C++

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UCLASS()\nclass AMyActor : public AActor\n{\n\tGENERATED_BODY()\n\n\tUPROPERTY()\n\tUPrimitiveComponent* PhysicalComp;\n\n\tAMyActor()\n\t{\n",
  "lines_of_code": 15,
  "id": 36017,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAxNywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--7bc9719a29a88688d43fb0fabc03eefff185a9d5adb95d4cf0c9d1445f55a494",
  "settings": {
    "is_hidden": false
  }
}
```

## Input Events

#### Unity

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "public class MyPlayerController : MonoBehaviour\n{\n\tvoid Update()\n\t{\n\t\tif (Input.GetButtonDown(&quot;Fire&quot;))\n\t\t{\n\t\t\t// ...\n\t\t}\n\t\tfloat Horiz = Input.GetAxis(&quot;Horizontal&quot;);\n\t\tfloat Vert = Input.GetAxis(&quot;Vertical&quot;);\n",
  "lines_of_code": 13,
  "id": 36018,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAxOCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--8f5d1f0ca38d12b16577447cb4cf3aa8c59f9e29ff2d39e497c26837cd5d998c",
  "settings": {
    "is_hidden": false
  }
}
```

#### UE C++

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UCLASS()\nclass AMyPlayerController : public APlayerController\n{\n\tGENERATED_BODY()\n\n\tvoid SetupInputComponent()\n\t{\n\t\tSuper::SetupInputComponent();\n\n\t\tInputComponent-&gt;BindAction(&quot;Fire&quot;, IE_Pressed, this, &amp;AMyPlayerController::HandleFireInputEvent);\n",
  "lines_of_code": 18,
  "id": 36019,
  "url_signature": "eyJzbmlwcGV0X2lkIjozNjAxOSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjI1KzAwOjAwIn0=--b3b9144797eeefbc4f1b2b47941ed05a1380d80692a08335ecb27656d210873e",
  "settings": {
    "is_hidden": false
  }
}
```

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/15504e00-984c-41e9-9db8-d1c5414b03d1)

This is what your input properties in your Project Settings might look like:

![Input settings in Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/7b31af9c-d644-47ba-94d0-a6fa414d6d49)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To learn more about how to set up input for your UE project, see <a data-document-id=\"3229155\" href=\"https://dev.epicgames.com/documentation/unreal-engine/input-in-unreal-engine?application_version=5.8\">Input</a>.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

## Further Reading

For more information related to the concepts above, we recommend that you review the following sections:

- [Gameplay Framework](https://dev.epicgames.com/documentation/unreal-engine/gameplay-framework-in-unreal-engine?application_version=5.8) - Covers core game systems such as game mode, player state, controllers, pawns, cameras, and more.
- [Gameplay Architecture](https://dev.epicgames.com/documentation/unreal-engine/programming-with-cpp-in-unreal-engine?application_version=5.8) - Reference for creating and implementing gameplay classes.
- [Gameplay Tutorials](https://dev.epicgames.com/documentation/unreal-engine/gameplay-tutorials-for-unreal-engine?application_version=5.8) - Tutorials for recreating common gameplay elements.
