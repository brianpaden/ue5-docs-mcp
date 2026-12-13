# Creating Gameplay in Unreal Engine

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-gameplay-in-unreal-engine-for-unity-developers

> Application Version: 5.8

Complex coding examples in Unreal Engine with side-by-side C#, C++, and Blueprint examples.

> [!NOTE]
> This page explains Unreal Engine (UE) gameplay programming concepts for Unity users. The explanations below assume you are familiar with Unity C# and want to learn UE C++ and Blueprint.

The examples below cover some common gameplay programming use cases in Unity C# and how to implement the same functionality in UE.

## Instantiating GameObject / Spawning Actor

In Unity, you use the `Instantiate` function to create new instances of objects. This function takes any `UnityEngine.Object` type (GameObject, MonoBehaviour, etc.), and makes a copy of it.

```csharp
public GameObject EnemyPrefab;
public Vector3 SpawnPosition;
public Quaternion SpawnRotation;

void Start()
{
	GameObject NewGO = (GameObject)Instantiate(EnemyPrefab, SpawnPosition, SpawnRotation);
	NewGO.name = "MyNewGameObject";
}
```

UE has two different functions to instantiate objects:

- `NewObject` creates new `UObject` types.
- `SpawnActor` spawns `AActor` types.

### UObjects and NewObject

Subclassing `UObject` in UE is similar to subclassing `ScriptableObject` in Unity. These are useful for gameplay classes that do not need to spawn into the world or have attached components as Actors do.

In Unity, if you created a subclass of `ScriptableObject`, you can instantiate it like this:

```csharp
MyScriptableObject NewSO = ScriptableObject.CreateInstance<MyScriptableObject>();
```

In UE, if you create a subclass of `UObject`, you can instantiate it like this:

```cpp
UMyObject* NewObj = NewObject<UMyObject>();
```

### AActors and SpawnActor

You can spawn Actors using the `SpawnActor` method on a World (`UWorld` in C++) object. Some UObjects and all Actors provide a `GetWorld` method to get the World object.

In the example below, we use those methods with an existing Actor's spawn parameters to emulate the functionality of Unity's `Instantiate` method.

#### Example

Below is the example AActor subclass, `AMyActor`. The default constructor initializes the `int32` and `USphereComponent*`.

Note the use of the `CreateDefaultSubobject` function. This function creates Components and assigns default properties to them. Sub-objects created with this function act as a default template, so you can modify them in a subclass or Blueprint.

```cpp
UCLASS()
class AMyActor : public AActor
{
	GENERATED_BODY()

	UPROPERTY()
	int32 MyIntProp;

	UPROPERTY()
	USphereComponent* MyCollisionComp;
```

<!-- truncated: 10 of 20 lines --> — see [source](creating-gameplay-in-unreal-engine-for-unity-developers.md)

This creates a clone of a `AMyActor`, including all member variables, UPROPERTYs, and Components.

```cpp
AMyActor* CreateCloneOfMyActor(AMyActor* ExistingActor, FVector SpawnLocation, FRotator SpawnRotation)
{
	UWorld* World = ExistingActor->GetWorld();
	FActorSpawnParameters SpawnParams;
	SpawnParams.Template = ExistingActor;
	World->SpawnActor<AMyActor>(ExistingActor->GetClass(), SpawnLocation, SpawnRotation, SpawnParams);
}
```

## Casting from One Type to Another

In this case, we get a component we know we have, then cast it to a specific type and conditionally do something.

#### Unity

```csharp
Collider collider = gameObject.GetComponent<Collider>;
SphereCollider sphereCollider = collider as SphereCollider;
if (sphereCollider != null)
{
		// ...
}
```

#### UE C++

```cpp
UPrimitiveComponent* Primitive = MyActor->GetComponentByClass(UPrimitiveComponent::StaticClass());
USphereComponent* SphereCollider = Cast<USphereComponent>(Primitive);
if (SphereCollider != nullptr)
{
		// ...
}
```

#### Blueprint

You can cast in Blueprint by using a **Cast to** node. For more detailed information, see [Casting Quick Start Guide](casting-quick-start-guide-in-unreal-engine.md).

## Destroying GameObject / Actor

| **Unity C#** ```csharp Destroy(MyGameObject); ``` | **UE C++** ```cpp MyActor->Destroy(); ``` | **Blueprint** ![Image](https://dev.epicgames.com/community/api/documentation/image/fb7488ae-917d-4d70-815c-670b453f3aa1) |
| --- | --- | --- |

## Destroying GameObject / Actor (with 1-Second Delay)

| **Unity C#** ```csharp Destroy(MyGameObject, 1); ``` | **UE C++** ```cpp MyActor->SetLifeSpan(1); ``` | **Blueprint** ![Image](https://dev.epicgames.com/community/api/documentation/image/01009987-7e14-4e3c-aeb8-9b7b6440cd81) |
| --- | --- | --- |

## Disabling GameObjects / Actors

| **Unity C#** ```csharp MyGameObject.SetActive(false); ``` | **UE C++** ```cpp // Hides visible components MyActor->SetActorHiddenInGame(true); // Disables collision components MyActor->SetActorEnableCollision(false); // Stops the Actor from ticking MyActor->SetActorTickEnabled(false); ``` | **Blueprint** ![Image](https://dev.epicgames.com/community/api/documentation/image/689707f7-b239-4c44-b508-176cc366d5ba) |
| --- | --- | --- |

## Accessing the GameObject / Actor from a Component

| **Unity C#** ```cpp GameObject ParentGO = MyComponent.gameObject; ``` | **UE C++** ```cpp AActor* ParentActor = MyComponent->GetOwner(); ``` | **Blueprint** ![Image](https://dev.epicgames.com/community/api/documentation/image/71a31ef3-bbac-4c45-a80c-47e6dd51d0da) |
| --- | --- | --- |

## Accessing a Component from the GameObject / Actor

#### Unity

```csharp
MyComponent MyComp = gameObject.GetComponent<MyComponent>();
```

#### UE C++

```cpp
UMyComponent* MyComp = MyActor->FindComponentByClass<UMyComponent>();
```

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/c5db4405-f52e-4d87-ac7c-042b50f408b7)

## Finding GameObjects / Actors

#### Unity

```csharp
// Find GameObject by name
GameObject MyGO = GameObject.Find("MyNamedGameObject");

// Find Objects by type
MyComponent[] Components = Object.FindObjectsOfType(typeof(MyComponent)) as MyComponent[];
foreach (MyComponent Component in Components)
{
		// ...
}
```

<!-- truncated: 9 of 16 lines --> — see [source](creating-gameplay-in-unreal-engine-for-unity-developers.md)

#### UE C++

```cpp
// Find UObjects by type
for (TObjectIterator<UMyObject> It; It; ++it)
{
	UMyObject* MyObject = *It;
	// ...
}

// Find Actor by name (also works on UObjects)
AActor* MyActor = FindObject<AActor>(nullptr, TEXT("MyNamedActor"));
```

<!-- truncated: 9 of 26 lines --> — see [source](creating-gameplay-in-unreal-engine-for-unity-developers.md)

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/68b9a54e-e28e-493a-9752-459ccf84a1f8)

![Image](https://dev.epicgames.com/community/api/documentation/image/9b61fae8-2c7b-44ee-b8f4-177ec88d94b1)

## Adding Tags to GameObjects / Actors

#### Unity

```csharp
MyGameObject.tag = "MyTag";
```

#### UE C++

```cpp
// Actors can have multiple tags
MyActor.Tags.AddUnique(TEXT("MyTag"));
```

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/26918efc-0d14-4aec-b8df-d9958cb268c3)

## Adding Tags to MonoBehaviours / ActorComponents

#### Unity

```csharp
// This changes the tag on the GameObject it is attached to
MyComponent.tag = "MyTag";
```

#### UE C++

```cpp
// Components have their own array of tags
MyComponent.ComponentTags.AddUnique(TEXT("MyTag"));
```

## Comparing Tags on GameObjects / Actors and MonoBehaviours / ActorComponents

#### Unity

```csharp
if (MyGameObject.CompareTag("MyTag"))
{
	// ...
}

// Checks the tag on the GameObject it is attached to
if (MyComponent.CompareTag("MyTag"))
{
	// ...
}
```

#### UE C++

```cpp
// Checks if an Actor has this tag
if (MyActor->ActorHasTag(FName(TEXT("MyTag"))))
{
	// ...
}
```

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/4384de8d-5bc9-4875-80df-4ff4d3911c1a)

#### UE C++

```cpp
// Checks if an ActorComponent has this tag
if (MyComponent->ComponentHasTag(FName(TEXT("MyTag"))))
{
	// ...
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

> [!NOTE]
> Collision Channels are the UE equivalent of layers in Unity. To learn more, refer to [Collision Filtering](https://www.unrealengine.com/en-US/blog/collision-filtering).

### RayCast vs. RayTrace

#### Unity

```csharp
GameObject FindGOCameraIsLookingAt()
{
	Vector3 Start = Camera.main.transform.position;
	Vector3 Direction = Camera.main.transform.forward;
	float Distance = 100.0f;
	int LayerBitMask = 1 << LayerMask.NameToLayer("Pawn");

	RaycastHit Hit;
	bool bHit = Physics.Raycast(Start, Direction, out Hit, Distance, LayerBitMask);
```

<!-- truncated: 9 of 17 lines --> — see [source](creating-gameplay-in-unreal-engine-for-unity-developers.md)

#### UE C++

```cpp
APawn* AMyPlayerController::FindPawnCameraIsLookingAt()
{
	// You can use this to customize various properties about the trace
	FCollisionQueryParams Params;
	// Ignore the player's pawn
	Params.AddIgnoredActor(GetPawn());

	// The hit result gets populated by the line trace
	FHitResult Hit;
```

<!-- truncated: 9 of 23 lines --> — see [source](creating-gameplay-in-unreal-engine-for-unity-developers.md)

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/c5c26aa0-10b0-4e48-8220-5c29bd8b5d11)

_Click the image for full size._

### Trigger Volumes

#### Unity

```csharp
public class MyComponent : MonoBehaviour
{
	void Start()
	{
		collider.isTrigger = true;
	}
	void OnTriggerEnter(Collider Other)
	{
		// ...
	}
```

<!-- truncated: 10 of 15 lines --> — see [source](creating-gameplay-in-unreal-engine-for-unity-developers.md)

#### UE C++

```cpp
UCLASS()
class AMyActor : public AActor
{
	GENERATED_BODY()

	// My trigger component
	UPROPERTY()
	UPrimitiveComponent* Trigger;

	AMyActor()
```

<!-- truncated: 10 of 25 lines --> — see [source](creating-gameplay-in-unreal-engine-for-unity-developers.md)

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/b9ddaf52-9b15-48d4-bc8b-3670d4e31452)

> [!TIP]
> To learn more about setting up collision responses, see [Collision](collision-in-unreal-engine.md).

### Kinematic Rigidbodies

#### Unity

```csharp
public class MyComponent : MonoBehaviour
{
	void Start()
	{
		rigidbody.isKinematic = true;
		rigidbody.velocity = transform.forward * 10.0f;
	}
}
```

#### UE C++

```cpp
UCLASS()
class AMyActor : public AActor
{
	GENERATED_BODY()

	UPROPERTY()
	UPrimitiveComponent* PhysicalComp;

	AMyActor()
	{
```

<!-- truncated: 10 of 15 lines --> — see [source](creating-gameplay-in-unreal-engine-for-unity-developers.md)

## Input Events

#### Unity

```csharp
public class MyPlayerController : MonoBehaviour
{
	void Update()
	{
		if (Input.GetButtonDown("Fire"))
		{
			// ...
		}
		float Horiz = Input.GetAxis("Horizontal");
		float Vert = Input.GetAxis("Vertical");
```

<!-- truncated: 10 of 13 lines --> — see [source](creating-gameplay-in-unreal-engine-for-unity-developers.md)

#### UE C++

```cpp
UCLASS()
class AMyPlayerController : public APlayerController
{
	GENERATED_BODY()

	void SetupInputComponent()
	{
		Super::SetupInputComponent();

		InputComponent->BindAction("Fire", IE_Pressed, this, &AMyPlayerController::HandleFireInputEvent);
```

<!-- truncated: 10 of 18 lines --> — see [source](creating-gameplay-in-unreal-engine-for-unity-developers.md)

#### Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/15504e00-984c-41e9-9db8-d1c5414b03d1)

This is what your input properties in your Project Settings might look like:

![Input settings in Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/7b31af9c-d644-47ba-94d0-a6fa414d6d49)

> [!TIP]
> To learn more about how to set up input for your UE project, see [Input](input-in-unreal-engine.md).

## Further Reading

For more information related to the concepts above, we recommend that you review the following sections:

- [Gameplay Framework](gameplay-framework-in-unreal-engine.md) - Covers core game systems such as game mode, player state, controllers, pawns, cameras, and more.
- [Gameplay Architecture](programming-with-cpp-in-unreal-engine.md) - Reference for creating and implementing gameplay classes.
- [Gameplay Tutorials](gameplay-tutorials-for-unreal-engine.md) - Tutorials for recreating common gameplay elements.
