# Casting Quick Start Guide

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/casting-quick-start-guide-in-unreal-engine

> Application Version: 5.8

Quick Start for the Casting communication method.

### Blueprint

#### Overview

Casting is a common communication method where you take a reference to an Actor and try to convert it to a different class. If the conversion is successful, then you can use Direct Actor communication to access its information and functionality.
This method requires a reference to the Actor in your Level so you can use the **Cast** node to try to convert it to a specific class. This communication method uses a one-to-one relationship between your working Actor and your target Actor.

#### Setup

1. Begin by creating a new **Games** > **Third Person** > **Blueprint** project named **BPCommunication**.. ![Image](https://dev.epicgames.com/community/api/documentation/image/07a3cafd-aadb-4ff5-b537-cdf3b4b69e3b)

#### Creating a Rotating Actor

For this example, you will create an Actor that begins rotating a Static Mesh when the player is nearby.

1. Right-click in the **Content Browser** and click **Blueprint Class** under the **Create Basic Asset** section. ![Image](https://dev.epicgames.com/community/api/documentation/image/e90212c3-d3f8-412c-99fc-82b1e533f0c9)
2. Select **Actor** as your Parent Class and name the Blueprint **BP\_RotateActor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/d1ba26ae-4127-4abb-8dac-16cf19fd788d)
3. Open the Blueprint by double-clicking it in the **Content Browser.** Then in the Blueprint editor window, go to the **Components** panel and click the **Add Component** button. Search for and select **Static Mesh**. This will add a Static Mesh component to the Blueprint. ![Image](https://dev.epicgames.com/community/api/documentation/image/d5664862-df1e-4e31-8c97-0f7f1b3e2a53)
4. With the **Static Mesh** component selected, go to the **Details** panel and click the **Static Mesh** dropdown. Search for and select **Shape\_Cube**. ![Image](https://dev.epicgames.com/community/api/documentation/image/440fd393-bfa5-483a-8411-d36605d0d2cc)
5. Right-click in the **Event Graph** to open the context sensitive search window and search for and select **AddActorLocalRotation** to add this node to the graph. ![Image](https://dev.epicgames.com/community/api/documentation/image/80db7f56-6838-4b3f-b6b1-804c49a54f88)
6. Connect the **AddActorLocalRotation** node to **Event Tick**. Set the **Z value** to **2.0**. ![Image](https://dev.epicgames.com/community/api/documentation/image/8f548a13-261b-4f0c-a014-3cceba529193)
7. **Compile** and **Save** the Blueprint.
8. Drag the **BP\_RotateActor** Actor into the Level and press **Play**. You should see the cube rotate continuously. ![Image](https://dev.epicgames.com/community/api/documentation/image/658996ac-7e4c-42d7-98fb-0259197c506c)
9. Now you will add a condition so the object spins only when the player is nearby. Right-click the **Event Graph** and add a **Branch** node. Connect the node between the output pin of **Event Tick** and the input pin of **AddActorLocalRotation** nodes. ![Image](https://dev.epicgames.com/community/api/documentation/image/4b8b9ab6-e6f0-4b23-9198-09f3621d120d)
10. Create a variable of type Boolean called **Can Rotate**and connect it to the **Condition** pin of the **Branch** node, as shown below. ![Image](https://dev.epicgames.com/community/api/documentation/image/5d3ea075-6770-421e-a303-e751647151ac)
11. **Compile** the Blueprint and set the **Default Value** of **CanRotate** to **False**. ![Image](https://dev.epicgames.com/community/api/documentation/image/cdffa5a0-9025-410d-8f37-ddd3735e0003)
12. Go to the **My Bueprints** tab and click the **+ Function** button to create a new function. Name the function **OverlappedPlayer**. ![Image](https://dev.epicgames.com/community/api/documentation/image/0060832a-0494-43a2-9390-7227471629a7)
13. With the function selected, go to the **Details** panel and click the **+ New Parameter** button. Name the new boolean parameter **Begin Overlap**. ![Image](https://dev.epicgames.com/community/api/documentation/image/6f32aa2f-0849-461e-983c-a7992dd298a7)
14. Drag the **CanRotate** variable inside the function and select **Set CanRotate**. Connect the **Overlapped Player** node to the **Set Can Rotate** node. Connect the **Begin Overlap** pin of the **Overlapped Player** node to the **Can Rotate** pin of the **Set Can Rotate** node, as seen below. ![Image](https://dev.epicgames.com/community/api/documentation/image/5fcaaca8-4f9c-4c77-aa94-bb5f63d8b4c5)
15. **Compile** and **Save** the Blueprint.

#### Modifying the Player Blueprint

In this section, you will modify the **ThirdPersonCharacter** Blueprint to cast to the **BP\_RotateActor** Actor and set its **Rotate** variable to **True** when you are nearby.

1. Open your **ThirdPersonCharacter** Blueprint.
2. In the Blueprint editor window, go to the **Components** panel and click the **Add Component** button. Search for and select **Sphere Collision**. This will add a Sphere Collision component to the Blueprint. ![Image](https://dev.epicgames.com/community/api/documentation/image/59310b32-d791-4150-aec3-f95feb877610)
3. With the **Sphere Collision** component selected, go to the **Details** panel and set the **Radius** to 200. ![Image](https://dev.epicgames.com/community/api/documentation/image/6df61e72-204d-4239-9245-d2e3ece8584d)
4. Right-click the **Sphere Collision** component and select the **OnComponentBeginOverlap** and **OnComponentEndOverlap** events to add them to the **Event Graph**. ![Image](https://dev.epicgames.com/community/api/documentation/image/01be82a3-8c83-4ecc-8e4b-d58ab93b47e9) ![Image](https://dev.epicgames.com/community/api/documentation/image/f9b45bfb-0b47-4e17-ba7b-7ae7cc956e32)
5. Drag from the **On Component Begin Overlap** node's **Other Actor** pin, then search for and select **cast to BP Rotate Object**. ![Image](https://dev.epicgames.com/community/api/documentation/image/8d0ecd29-e867-4d32-8ff3-0b078a7094a8)
6. Drag from the **As BP Rotate Object** pin and search for and select **Overlapped Player**. Enable the **Begin Overlap** pin of the **Overlapped Player** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/3261da8d-d116-4fdf-a429-699f25c3523f) ![Image](https://dev.epicgames.com/community/api/documentation/image/8a76f992-953f-473e-9ad1-d2def72ec82b)
7. Repeat steps 5 and 6 to attach the same nodes to the **On Component End Overlap** node. Disable the **Begin Overlap** pin of the **Overlapped Player** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/5156fbd7-4cae-48f5-9fec-945aa8aac5c9)
8. **Compile** and **Save** the Blueprint.
9. Press **Play** and approach the **BP\_RotateActor** Actor to see it rotate only when the player is nearby. ![Image](https://dev.epicgames.com/community/api/documentation/image/e29b3dfc-024e-4463-9f6a-93c0d89332eb)

#### Next Steps

Now that you know how to use casting, take a look at the other types of communication referenced in the  documentation page.

### C++

#### Overview

Casting Blueprint classes is a common communication type, in which you use a reference to an Actor class Blueprint and convert it to a different class. If this conversion is successful, then you can use Direct Blueprint communication to access its information and functionality.

This method requires a reference to the Actor class Blueprint in your Level so you can use the **Cast** node to try to convert it to a specific class. This communication type uses a one-to-one relationship between your working Actor class Blueprint to your target Actor class Blueprint.

In this Quick Start guide, you will learn how to create an Actor in C++, that has the Blueprint casting functionality used to access information from a target Blueprint.

#### Setup

1. Begin by creating a new **Games** > **Third Person** > **C++** project named **BPCommunication**. ![Image](https://dev.epicgames.com/community/api/documentation/image/e3dc2f8e-bb9a-45e9-bd24-5367e1cc86b2)

#### Creating a Rotating Actor

For this example, you will create an Actor class Blueprint that has the functionality to rotate its Static Mesh Component when the player is nearby.

1. From the [C++ Class Wizard](using-the-cplusplus-class-wizard-in-unreal-engine.md), create a new Actor class named **RotatingActor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/88b95221-9481-4c95-b386-3ad7aa12bd20)
2. In the class defaults of your **RotatingActor.h** implement the following code. ```cpp public: void SetbCanRotate(bool value); protected: // Called when the game starts or when spawned virtual void BeginPlay() override; void RotateActor(); bool bCanRotate; ``` <!-- truncated: 10 of 13 lines --> — see [source](casting-quick-start-guide-in-unreal-engine.md)
3. Navigate to your **RotatingActor.cpp** and declare the following code in the constructor **ARotatingActor::ARotatingActor** ```cpp ARotatingActor::ARotatingActor() { RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("SceneComponent")); MeshComp = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("StaticMesh")); MeshComp->SetupAttachment(RootComponent, FAttachmentTransformRules::KeepRelativeTransform); bCanRotate = false; } ```
4. Implement the following code for your **ARotatingActor::RotateActor** method. ```cpp void ARotatingActor::RotateActor() { AddActorLocalRotation(ActorRotation); } ```
5. Navigate to the **ARotatingActor::Tick** method and implement the following code. ```cpp void ARotatingActor::Tick(float DeltaTime) { Super::Tick(DeltaTime); if (bCanRotate) { RotateActor(); } } ```

#### Finished Code

RotatingActor.h

```cpp
#pragma once
	#include "CoreMinimal.h"
	#include "GameFramework/Actor.h"
	#include "RotatingActor.generated.h"

	UCLASS()
	class BPCOMMUNICATION_API ARotatingActor : public AActor
	{
	GENERATED_BODY()
```

<!-- truncated: 9 of 31 lines --> — see [source](casting-quick-start-guide-in-unreal-engine.md)

RotatingActor.cpp

```cpp
#include "RotatingActor.h"

	// Sets default values
	ARotatingActor::ARotatingActor()
	{
		// Set this actor to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
		PrimaryActorTick.bCanEverTick = true;
		RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("SceneComponent"));
		MeshComp = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("MeshComp"));
		MeshComp->SetupAttachment(RootComponent, FAttachmentTransformRules::KeepRelativeTransform);
```

<!-- truncated: 10 of 39 lines --> — see [source](casting-quick-start-guide-in-unreal-engine.md)

1. **Compile** your code.
2. In the editor, navigate to your **C++ Classes folder**, right-click your **RotatingActor** and from the **C++ class actions** dropdown menu, select **Create Blueprint class based on RotatingActor** named **BP\_RotatingActor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/0cbcec2e-20cf-44f6-9036-96af6166c9ef)
3. In the class defaults for your **BP\_RotatingActor** Blueprint, navigate to the **Components** tab, select the **MeshComp** **Static Mesh Component**, then navigate to the **Details panel** and from the **Static Mesh category**,select the arrow next to the **Static Mesh variable**. Lastly, from the dropdown menu, select the **Shape\_Cube** static mesh. ![Image](https://dev.epicgames.com/community/api/documentation/image/58dd2019-689e-4b11-9408-ffd0c964ffc5)
4. **Compile** and **save** your Blueprint.
5. From the **Content Browser**, drag an instance of your **Bp\_RotatingActor** into the Level. ![Image](https://dev.epicgames.com/community/api/documentation/image/3373d921-8280-4990-99e3-b59dc5a68238)

#### Modifying the Third Person Character Class

In this section, you will modify the **BPCommunicationCharacter** classto cast to the **Rotating Actor** class and set the **bCanRotate** variable to **True** when your player is nearby.

1. Open your **BPCommunicationCharacter.h** and implement the following. ```cpp protected: virtual void NotifyActorBeginOverlap(AActor* OtherActor); virtual void NotifyActorEndOverlap(AActor* OtherActor); class USphereComponent* SphereComp; ```
2. In your **BPCommunicationCharacter.cpp** include the following class libraries ```cpp #include "RotatingActor.h" #include "Components/SphereComponent.h" ```
3. From the constructor **ABPCommunicaionCharacter::BPCommunicationCharacter** declare the following code. ```cpp SphereComp = CreateDefaultSubobject<USphereComponent>(TEXT("SphereComp")); SphereComp->AttachToComponent(GetMesh(), FAttachmentTransformRules::KeepRelativeTransform); SphereComp->SetSphereRadius(200); ```
4. Next, implement the **ABPCommunicationCharacter::NotifyActorBeginOverlap**, and **ABPCommunicationCharacter::NotifyActorEndOverlap**. ```cpp void ABPCommunicationCharacter::NotifyActorBeginOverlap(AActor* OtherActor) { if (ARotatingActor* RotatingActorCheck =Cast<ARotatingActor>(OtherActor)) { ActorCheck->SetbCanRotate(true); } } void ABPCommunicationCharacter::NotifyActorEndOverlap(AActor* OtherActor) { ``` <!-- truncated: 10 of 15 lines --> — see [source](casting-quick-start-guide-in-unreal-engine.md)
5. Compile your code.

#### Finished Code

BpCommunicationCharacter.h

```cpp
// Copyright Epic Games, Inc. All Rights Reserved.
	#pragma once
	#include "CoreMinimal.h"
	#include "GameFramework/Character.h"
	#include "BPCommunicationCharacter.generated.h"

	UCLASS(config=Game)
	class ABPCommunicationCharacter : public ACharacter
	{
		GENERATED_BODY()
```

<!-- truncated: 10 of 77 lines --> — see [source](casting-quick-start-guide-in-unreal-engine.md)

BpCommunication.cpp

```cpp
// Copyright Epic Games, Inc. All Rights Reserved.
	#include "BPCommunicationCharacter.h"
	#include "HeadMountedDisplayFunctionLibrary.h"
	#include "Camera/CameraComponent.h"
	#include "Components/CapsuleComponent.h"
	#include "Components/InputComponent.h"
	#include "GameFramework/CharacterMovementComponent.h"
	#include "GameFramework/Controller.h"
	#include "GameFramework/SpringArmComponent.h"
	#include "CeilingLight.h"
```

<!-- truncated: 10 of 164 lines --> — see [source](casting-quick-start-guide-in-unreal-engine.md)

1. Press Play and approach the **BP\_RotateActor** Actor to see it rotate only when the player is nearby. ![Image](https://dev.epicgames.com/community/api/documentation/image/89bc4752-1064-4dd8-9c98-19104ce66cd3)

#### Next Steps

Now that you know how to use Blueprint casting, take a look at the other communication types referenced in the  documentation page.
