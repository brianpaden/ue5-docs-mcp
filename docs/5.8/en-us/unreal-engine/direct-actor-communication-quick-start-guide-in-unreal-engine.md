# Direct Actor Communication Quick Start Guide

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/direct-actor-communication-quick-start-guide-in-unreal-engine

> Application Version: 5.8

Quick Start for the Direct Actor Communication method.

### Blueprint

#### Overview

Direct Actor communication is a common method of sharing information between Actors in your Level.
This method requires a reference to the target Actor so you can access it from your working Actor. This communication method uses a one-to-one relationship between your working Actor and your target Actor.
In this Quick Start guide, you will learn how to use direct Actor communication to access information from a target Actor in order to use its functions.

#### 1 - Required Setup

1. In the **New Project Categories** section of the menu, select **Games** and click **Next**. ![Image](https://dev.epicgames.com/community/api/documentation/image/43c7e21d-3105-407a-b742-4d224d115b8f)
2. Select the **Third Person** template and click **Next**. ![Image](https://dev.epicgames.com/community/api/documentation/image/ffe81583-4703-4171-987d-d1238e6d29ef)
3. Select the **Blueprint** and **With Starter Content** options and click **Create Project**. ![Image](https://dev.epicgames.com/community/api/documentation/image/26945a1c-63eb-4f56-835c-db504e782c08)

##### Section Results

You have created a new Third Person project and are now ready to learn about direct Actor communication.

#### 2 - Adding Direct Actor Communication

1. Go to **Starter Content > Blueprints** inside the **Content Browser** and drag the **Blueprint\_CeilingLight** actor into the Level. ![Image](https://dev.epicgames.com/community/api/documentation/image/949afbf1-d18d-4737-94ef-493947cec8a1)
2. Select your **ThirdPersonCharacter** Actor in the Level and position it closer to the lamp. ![Image](https://dev.epicgames.com/community/api/documentation/image/2f49cd3a-d27b-407e-847f-c79ee5d648a3)
3. With your **ThirdPersonCharacter** Actor selected, go to the **World Outliner** and click **Edit ThirdPersonCharacter** to open the Blueprint editor. ![Image](https://dev.epicgames.com/community/api/documentation/image/4c5506d8-240e-4a2c-a889-0da25033f90d)
4. Go to the **Variables** section and click the **+ Variable** button to create a new variable. ![Image](https://dev.epicgames.com/community/api/documentation/image/d4460372-d648-49c8-accd-3cfa445f371b)
5. Name the variable **LampReference**.
6. Go to the **Details** panel and click the **Variable Type** dropdown. Search for and select the **Object Reference** for the **Blueprint Ceiling Light** as shown below. ![Image](https://dev.epicgames.com/community/api/documentation/image/922ce76b-8bfe-40ce-a99a-976c483f6730)
7. Finally, enable the **Instance Editable** checkbox and **Compile** and **Save** the Blueprint. ![Image](https://dev.epicgames.com/community/api/documentation/image/65b472a0-7f8b-4336-aa44-1b4e78adc1f5)
8. In the **Event Graph**, right-click and search for and select the **F** key to create the input node. ![Image](https://dev.epicgames.com/community/api/documentation/image/2a018f9e-dea3-45f1-96e5-1aa5de7340b1)
9. Drag from the **Pressed** pin of the **F Key** node and search for and select **Flip Flop**. ![Image](https://dev.epicgames.com/community/api/documentation/image/bae479f0-ecc5-4331-82c1-b2f9ed4aaf4b)
10. Drag the **Lamp Reference** variable into the **Event Graph** and select **Get LampReference**. Drag from the pin and search for and select **Get Point Light 1**. ![Image](https://dev.epicgames.com/community/api/documentation/image/dd6680b5-2fe6-416f-91c0-d085fb3b3c62)
11. Drag from the **Point Light 1** pin and search for and select **Set Visibility**. Connect the **A pin** from the **Flip Flop** node to the **Set Visibility** node as shown below. ![Image](https://dev.epicgames.com/community/api/documentation/image/ad8121e5-31bd-4567-9296-bc5e8c4abbf9)
12. Copy the **Lamp Reference**, **Point Lamp 1**, and **Set Visibility** nodes and connect them to the **B** Pin of the **Flip Flop** Node. Enable the **New Visibility** checkbox as shown below. ![Image](https://dev.epicgames.com/community/api/documentation/image/bdb3fd1f-af76-4123-9e61-ae2c41a4580b)
13. **Compile** and **Save** the Blueprint.

##### Section Results

In this section you modified your **ThirdPersonCharacter** Blueprint Actor to use a reference to the lamp Actor and turn the lamp on and off by pressing the F key.

#### 3 - Interacting with the Lamp Actor

1. Select the **ThirdPersonCharacter** Actor in your Level and from the **Details** panel click the **Lamp Reference** dropdown. Search for and select the **Blueprint\_CeilingLight** Blueprint. ![Image](https://dev.epicgames.com/community/api/documentation/image/4a1b5a48-f0a8-4565-acb8-4ddcb76d186b)
2. Press Play to go into Play Mode and press the **F key** to turn the lamp on and off. ![Image](https://dev.epicgames.com/community/api/documentation/image/a14e2b74-ce94-4927-89b1-f1050afae602)

##### Section Results

In this section you added the Ceiling Lamp Actor reference to the **ThirdPersonCharacter** Blueprint Actor and you turned the light on and off by pressing the F key.

#### Next Steps

Now that you know how to use direct Actor communication, take a look at the other types of communication referenced in the  documentation page.

### C++

#### Overview

Direct Actor communication is a common method of sharing information between Actors in your Level.
This method requires a reference to the target Actor so you can access it from your working Actor. This communication method uses a one-to-one relationship between your working Actor and your target Actor.
In this Quick Start guide, you will learn how to use direct Actor communication to access information from a target Actor in order to use its functions.

#### 1 - Required Setup

1. In the **New Project Categories** section of the menu, select **Games** and click **Next**. ![Image](https://dev.epicgames.com/community/api/documentation/image/a0abdaa5-bd2f-4a04-8f08-d6f6a10ac627)
2. Select the **Third Person** template and click **Next**. ![Image](https://dev.epicgames.com/community/api/documentation/image/5a8a8cdb-0121-4f67-8d77-3996ec1d8093)
3. Select **C++** and **With Starter Content** options and click **Create Project**. ![Image](https://dev.epicgames.com/community/api/documentation/image/160635fb-3849-4f14-962f-84cd614634e4)

##### Section Results

You have created a new Third Person project and are now ready to learn about direct Blueprint communication.

#### 2 - Creating the Ceiling Light Actor

1. From the [C++ Class Wizard](using-the-cplusplus-class-wizard-in-unreal-engine.md), create a new Actor class named **CeilingLight**. ![Image](https://dev.epicgames.com/community/api/documentation/image/9b5dd294-fca5-4e7c-9429-b3140969d80a)
2. In the class defaults of **CeilingLight.h** implement the following code. ```cpp protected: UPROPERTY(EditInstanceOnly, BlueprintReadWrite) USceneComponent* SceneComp; UPROPERTY(EditInstanceOnly, BlueprintReadWrite) class UPointLightComponent* PointLightComp; UPROPERTY(EditInstanceOnly, BlueprintReadWrite) UStaticMeshComponent* StaticMeshComp; ``` <!-- truncated: 10 of 21 lines --> — see [source](direct-actor-communication-quick-start-guide-in-unreal-engine.md)
3. Next navigate to **CeilingLight.Cpp** and declare the following Include library. ```cpp #include "Components/PointLightComponent.h" ```
4. From the constructor **ACeilingLight::CeilingLight** declare the following. ```cpp ACeilingLight::ACeilingLight() { // Set this actor to call Tick() every frame. You can turn this off to improve performance if you don't need it. PrimaryActorTick.bCanEverTick = true; SceneComp = CreateDefaultSubobject<USceneComponent>(TEXT("SceneComp")); PointLightComp = CreateDefaultSubobject<UPointLightComponent>(TEXT("PointLightComp")); StaticMeshComp = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("StaticMeshComp")); SceneComp = RootComponent; PointLightComp->AttachToComponent(SceneComp,FAttachmentTransformRules::KeepRelativeTransform); StaticMeshComp->AttachToComponent(SceneComp, FAttachmentTransformRules::KeepRelativeTransform); ``` <!-- truncated: 10 of 19 lines --> — see [source](direct-actor-communication-quick-start-guide-in-unreal-engine.md)
5. Compile your code.

#### Finished Code

CeilingLight.h

```cpp
// Fill out your copyright notice in the Description page of Project Settings.
	#pragma once

	#include "CoreMinimal.h"
	#include "GameFramework/Actor.h"
	#include "CeilingLight.generated.h"

	UCLASS()
	class BPCOMMUNICATION_API ACeilingLight : public AActor
	{
```

<!-- truncated: 10 of 47 lines --> — see [source](direct-actor-communication-quick-start-guide-in-unreal-engine.md)

CeilingLight.cpp

```cpp
//Copyright Epic Games, Inc. All Rights Reserved.
	#include "CeilingLight.h"
	#include "Components/PointLightComponent.h"

	// Sets default values
	ACeilingLight::ACeilingLight()
	{
		// Set this actor to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
		PrimaryActorTick.bCanEverTick = true;
		SceneComp = CreateDefaultSubobject<USceneComponent>(TEXT("SceneComp"));
```

<!-- truncated: 10 of 51 lines --> — see [source](direct-actor-communication-quick-start-guide-in-unreal-engine.md)

1. From the **C++ Classes folder**, right-click your **CeilingLight** Actor, then from the **C++ Class Actions** dropdown menu, select **Create Blueprint class based on CeilingLight**. Name your Blueprint **BP\_CeilingLight**. ![Image](https://dev.epicgames.com/community/api/documentation/image/0d60e7cb-7b84-460c-96ac-f23399bb40fb)
2. From the **BP\_CeilingLight** class defaults, navigate to the **Components** panel, then select the **StaticMeshComp**. ![Image](https://dev.epicgames.com/community/api/documentation/image/48362a6c-d8f6-46cb-8857-7cfd381589b3)
3. From the **Details** panel, navigate to the **Static Mesh category**, select the dropdown arrow next to the **Static Mesh** variable, then search and select for **SM\_Lamp\_Ceiling**. ![Image](https://dev.epicgames.com/community/api/documentation/image/604ff94f-3a76-45b6-b26d-8c005611cac9)
4. Compile and save your Blueprint.
5. From the **Content Browser**, drag an instance of your **BP\_CeilingLight Actor** into your Level. ![Image](https://dev.epicgames.com/community/api/documentation/image/6f52846e-70d8-418f-84a9-b1dd922bc398)

#### Modifying the ThirdPersonCharacter Class

1. Navigate to your C++ Classes folder, and double-click the **BPCommunicationCharacter** class to open its **BPCommunicationCharacter.h**, then declare the following code in the class defaults. ```cpp protected: UPROPERTY(EditInstanceOnly, BlueprintReadWrite) class ACeilingLight* CeilingLightToToggle; void ToggleCeilingLight(); ```
2. Navigate to your **BPCommunicationCharacter.cpp**, and declare the following include. ```cpp #include "CeilingLight.h" ```
3. Implement your **ABPCommunicationCharacter::ToggleCeilingLight** method. ```cpp void ABPCommunicationCharacter::ToggleCeilingLight() { if (CeilingLightToToggle) { CeilingLightToToggle->TurnOffLight(); } } ```
4. Navigate to the **ABPCommunicationCharacter::SetupPlayerInputComponent** method and declare the following. ```cpp PlayerInputComponent->BindAction("Use", IE_Pressed, this, &ABPCommunicationCharacter::ToggleCeilingLight); ```
5. In the **Editor**, navigate to **Edit > Project Settings > Input**. From the **Bindings** category, navigate to the **Action Mappings** then click the **Add (+)** button to create a new **Action mapping** named **Use**, and select the **E** key for the **key value**. ![Image](https://dev.epicgames.com/community/api/documentation/image/85db4feb-1b4e-453a-ac6d-ec6c862b35de)
6. Compile your code.

#### Finished Code

BPCommunicationCharacter.h

```cpp
// Copyright Epic Games, Inc. All Rights Reserved.
	#pragma once

	#include "CoreMinimal.h"
	#include "GameFramework/Character.h"
	#include "BPCommunicationCharacter.generated.h"

	UCLASS(config=Game)
	class ABPCommunicationCharacter : public ACharacter
	{
```

<!-- truncated: 10 of 77 lines --> — see [source](direct-actor-communication-quick-start-guide-in-unreal-engine.md)

BPCommunicationCharacter.cpp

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

<!-- truncated: 10 of 142 lines --> — see [source](direct-actor-communication-quick-start-guide-in-unreal-engine.md)

#### 3 - Interacting with the Lamp Blueprint

1. Select your **ThirdPersonCharacter** Blueprint in the Level and position it closer to the lamp. ![Image](https://dev.epicgames.com/community/api/documentation/image/cde79130-9806-42ad-94f2-c5582114f301)
2. With your **ThirdPersonCharacter** selected, navigate to the **Details** panel, then from the BPCommunication Character category, find the **Ceiling Light To Toggle** variable, and select the arrow adjacent to it. From the dropdown menu, search for and select the **BP\_CeilingLight** Actor. ![Image](https://dev.epicgames.com/community/api/documentation/image/98edd89a-cac2-4909-9495-a63de341f65f)
3. Press **Play** to go into **PlE** (Play-in Editor) mode and press the **E key** to turn the lamp on and off. ![Image](https://dev.epicgames.com/community/api/documentation/image/52aedfc2-c0dd-4fd4-a511-f46f575345cc)

##### Section Results

In this section you added the Ceiling Light Actor reference to the **ThirdPersonCharacter** Blueprint and you turned the light on and off by pressing the E key.

#### Next Steps

Now that you know how to use direct Blueprint communication type, take a look at the other communication types referenced in the  documentation page.
