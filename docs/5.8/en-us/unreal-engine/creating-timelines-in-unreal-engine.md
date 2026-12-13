# Creating Timelines

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-timelines-in-unreal-engine

> Application Version: 5.8

This document contains an overview of how to create Timeline nodes in Blueprints and C++.

### Blueprint

#### Creating Timelines

You can create your own **Timeline Component** in an **Actor** Blueprint by following these steps.

1. From the **Content Browser**, select **Add+** > **Blueprint Class** and create a new Actor Blueprint named **BP\_TimelineActor**. The **Pick Parent Class** dialog appears. ![Image](https://dev.epicgames.com/community/api/documentation/image/d38a390d-c7a9-4c00-8252-cb8e9a97869e)
2. In the **Class Defaults**, right-click on the **Event Graph**, to display the **Blueprint Context Menu**, search for and select **Add Timeline**. ![Image](https://dev.epicgames.com/community/api/documentation/image/9e804101-c573-49eb-bb88-12b262fcd183)

A new Timeline node appears on the Event Graph.

![Image](https://dev.epicgames.com/community/api/documentation/image/79049274-4482-4613-8cba-03db75294f21)

When a Timeline is added to your Blueprint class, you will be able to see it listed in the **My Blueprint** tab.

![Image](https://dev.epicgames.com/community/api/documentation/image/da5d1238-a872-436e-8b86-8935c9dbd4e5)

#### Timeline Variables

Once you have created a Timeline, you will notice it becomes available as a variable in the **My Blueprint** tab. This is done to provide a reference to the Timeline component, and is useful when utilizing the Timeline nodes. These nodes exist to allow access to certain features of a Timeline, such as its play rate.

![Image](https://dev.epicgames.com/community/api/documentation/image/8fa84ebb-0ddf-4cb0-9394-491cc92016ed)

For example, you can use the **Get Timeline 0** variable to query the current Play Rate value of that Timeline.

![Image](https://dev.epicgames.com/community/api/documentation/image/123e7313-7171-4e38-9409-786ce5822043)

A wide variety of such nodes exist, providing the capabilities to query values and control behavior of your Timeline nodes. For a complete list of the available Timeline nodes and their functionality, see the [Timeline Nodes](timelines-nodes-in-unreal-engine.md) page.

#### Creating a Timeline Event

**Timeline Events** provide functionality to a **Timeline Component** to handle your own custom events or functions. Follow the steps below for an example on how to implement your own event.

1. Open **BP\_TimelineActor**, drag off the **execution pin** of the **Begin Play** node and search for and select **Add Timeline**. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_Event Name="K2Node_Event_0" EventReference=(MemberParent=Class'"/Script/Engine.Actor"',MemberName="ReceiveBeginPlay") bOverrideFunction=True NodePosY=-128 bCommentBubblePinned=True NodeGuid=5FBA33CC4CC8CB4ED0DE10802AEC6150 CustomProperties Pin (PinId=04DC4F854BB6BB3B469928A3D262B532,PinName="OutputDelegate",Direction="EGPD_Output",PinType.PinCategory="delegate",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(MemberParent=Class'"/Script/Engine.Actor"',MemberName="ReceiveBeginPlay"),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=493D6ECC48C47DAF19E698BF937AB787,PinName="then",Direction="EGPD_Output",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_Timeline_0 7B94569E4931CB05569B779BA7053DE2,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) End Object Begin Object Class=/Script/BlueprintGraph.K2Node_Timeline Name="K2Node_Timeline_0" ``` <!-- truncated: 10 of 27 lines --> — see [source](creating-timelines-in-unreal-engine.md)
2. Drag off the **Finished** pin of the **Timeline\_0** node, search for and add **Print String** node. Input the string "**Timeline Finished**" to the **text field**. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_CallFunction Name="K2Node_CallFunction_3" FunctionReference=(MemberParent=Class'"/Script/Engine.KismetSystemLibrary"',MemberName="PrintString") NodePosX=432 NodePosY=-128 AdvancedPinDisplay=Hidden EnabledState=DevelopmentOnly NodeGuid=C2E617C34EF5512E11FFEF9545AC379A CustomProperties Pin (PinId=1941A1CD45D63F98C92FB1AA49279290,PinName="execute",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_Timeline_0 AEAD3EDD4B931BA678F86DBDD5D365C2,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=B5FA1DB14BEC1B77DDD8D5A441E574DB,PinName="then",Direction="EGPD_Output",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=95EA3B1449CB53545C29F38249A31A77,PinName="self",PinFriendlyName=NSLOCTEXT("K2Node", "Target", "Target"),PinType.PinCategory="object",PinType.PinSubCategory="",PinType.PinSubCategoryObject=Class'"/Script/Engine.KismetSystemLibrary"',PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,DefaultObject="/Script/Engine.Default__KismetSystemLibrary",PersistentGuid=00000000000000000000000000000000,bHidden=True,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) ``` <!-- truncated: 10 of 18 lines --> — see [source](creating-timelines-in-unreal-engine.md)
3. Your final Blueprint Script should look as following: **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_Event Name="K2Node_Event_0" EventReference=(MemberParent=Class'"/Script/Engine.Actor"',MemberName="ReceiveBeginPlay") bOverrideFunction=True NodePosX=-16 NodePosY=-128 bCommentBubblePinned=True NodeGuid=5FBA33CC4CC8CB4ED0DE10802AEC6150 CustomProperties Pin (PinId=04DC4F854BB6BB3B469928A3D262B532,PinName="OutputDelegate",Direction="EGPD_Output",PinType.PinCategory="delegate",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(MemberParent=Class'"/Script/Engine.Actor"',MemberName="ReceiveBeginPlay"),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=493D6ECC48C47DAF19E698BF937AB787,PinName="then",Direction="EGPD_Output",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_Timeline_0 7B94569E4931CB05569B779BA7053DE2,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) End Object ``` <!-- truncated: 10 of 46 lines --> — see [source](creating-timelines-in-unreal-engine.md)
4. Click **Compile** and **Save** buttons. ![Image](https://dev.epicgames.com/community/api/documentation/image/7f0be974-5d1c-48e1-bea1-01268fe52dc0)
5. Close the **Blueprint Editor** and navigate to the **Content Browser**. Find your **BP\_TimelineActor** and drag off it into the **Level**. ![Image](https://dev.epicgames.com/community/api/documentation/image/f5211b8e-8069-4149-bd23-e991318d414f)
6. Click **Play** button for checking result. ![After a default Timeline length of 5 seconds, The text "Timeline Finished" will appear on the top left corner of the viewport.](https://dev.epicgames.com/community/api/documentation/image/82f57657-859f-4f88-a86d-850f0506e10c)

#### Renaming Timelines

When using multiple Timelines in your Blueprints, it is important to name each Timeline accordingly. By default, all Timelines are named **"Timeline\_n"** where **n** is a serialized number at the end. You can rename a Timeline by right-clicking it within the **Graph** tab or in the **My Blueprint** tab and selecting **Rename**.

![Image](https://dev.epicgames.com/community/api/documentation/image/62af4fd0-9966-4040-8116-0a58b9848f05)

#### Opening the Timeline Editor

Creating a timeline may not be useful unless you set it up with something to perform. For more information on editing Timelines, please see the [Timeline Editing page](programming-and-scripting/blueprints-visual-scripting/UserGuide/Timelines/Editor).

### C++

#### Creating Timelines

You can create and instantiate your own **Timeline Component** in an **Actor** class by following the steps below.

1. Navigate to your **C++ Classes folder** and click the **Add+**. From the drop down menu select **New C++ Class**. ![Image](https://dev.epicgames.com/community/api/documentation/image/2510967e-2b64-4745-b4ce-329fdc714423)
2. Select **Actor** class as a **Parent Class**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/82200c30-59fc-4ab8-86b0-f8eb9d05b056)
3. Name created Actor class **Timeline Actor**. ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/a4753060-0e69-44a5-adfd-1ba3dc55bb9c)
4. Navigate to your `TimelineActor.h` file and include following `TimelineComponent` class library. TimelineActor.h ```cpp #include "Components/TimelineComponent.h" ```
5. Implement the following class declaration inside the TimelineActor class defintion: TimelineActor.h ```cpp protected: UPROPERTY(EditAnywhere, BlueprintReadWrite) UTimelineComponent* ExampleTimelineComp; ``` > [!NOTE] > In this code sample, you use the [Property Specifier Tags](unreal-engine-uproperties.md), **EditAnywhere**, and **BlueprintReadWrite**.
6. Navigate to the `TimelineActor.cpp` file, then add the following code to your TimelineActor constructor `ATimelineActor::ATimelineActor()` TimelineActor.cpp ```cpp ATimelineActor::ATimelineActor() { // Set this actor to call Tick() every frame. You can turn this off to improve performance if you don't need it. PrimaryActorTick.bCanEverTick = true; ExampleTimelineComp = CreateDefaultSubobject<UTimelineComponent>(TEXT("TimelineComponent")); } ```
7. **Compile** your code.
8. Navigate to the **C++ classes folder**, right-click on your **TimelineActor** and create a Blueprint based on your TimelineActor class. Name it **Bp\_TimelineActor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/a169b69a-e154-4920-b71d-f124b0048acb)
9. Once you have created your TimelineActor Blueprint, you can view the **Class Defaults**. From the **Components** tab, you should see your example Timeline Component. ![Image](https://dev.epicgames.com/community/api/documentation/image/2a15cd95-3df9-4d65-845c-8b101a5b416e)

##### Work-In-Progress Code

TimelineActor.h

```cpp
#pragma once
	#include "Components/TimelineComponent.h"
	#include "CoreMinimal.h"
	#include "GameFramework/Actor.h"
	#include "TimelineActor.generated.h"

	UCLASS()
	class CPPTIMELINE_API ATimelineActor : public AActor
	{
		GENERATED_BODY()
```

<!-- truncated: 10 of 27 lines --> — see [source](creating-timelines-in-unreal-engine.md)

TimelineActor.cpp

```cpp
#include "TimelineActor.h"

	// Sets default values
	ATimelineActor::ATimelineActor()
	{
		// Set this actor to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
		PrimaryActorTick.bCanEverTick = true;
		ExampleTimelineComp = CreateDefaultSubobject<UTimelineComponent>(TEXT("TimelineComponent"));
	}
```

<!-- truncated: 9 of 21 lines --> — see [source](creating-timelines-in-unreal-engine.md)

#### Timeline Variables

When you create a Timeline Component in C++ using `UProperty Specifiers`, it will become available as a variable in your **Components** tab. This may be useful for designers who would
like to continue to make iterations to your TimelineComponent via Blueprint Scripting.

![Image](https://dev.epicgames.com/community/api/documentation/image/443b21a7-8228-4b93-b192-be5ba5d447a2)

> [!NOTE]
> Image above shows using the native C++ Timeline Variable to get the Current Play Rate value of the Timeline in Blueprint.

For a complete list of the available Blueprint Timeline nodes and their functionality please see the [Timeline nodes](timelines-nodes-in-unreal-engine.md) page.

#### Creating a FTimeLineEvent

Timeline Events (`FOnTimelineEvent`) are [Dynamic Delegates](dynamic-delegates-in-unreal-engine.md) that provide functionality to a Timeline Component to handle an Event.
Follow the steps below to create your own `FTimeLineEvent` to be bound to your Timeline Component's finished functionality.

1. Navigate to `TimelineActor.h` file and declare the following code in the **Class Definition**: TimelineActor.h ```cpp protected: //Delegate signature for the function which will handle our Finished event. FOnTimelineEvent TimelineFinishedEvent; UFUNCTION() void TimelineFinishedFunction(); ```
2. Navigate to `TimelineActor.cpp` and implement the following code: TimelineActor.cpp ```cpp void ATimelineActor::TimelineFinishedFunction() { UE_LOG(LogTemp, Warning, TEXT("Finished Event Called.")); } ```
3. Navigate to `ATimelineActor::BeginPlay()` method, and implement the following code: TimelineActor.cpp ```cpp // Called when the game starts or when spawned void ATimelineActor::BeginPlay() { Super::BeginPlay(); TimelineFinishedEvent.BindUFunction(this, FName("TimelineFinishedFunction")); ExampleTimelineComp->SetTimelineFinishedFunc(TimelineFinishedEvent); ExampleTimelineComp->PlayFromStart(); } ``` You have now successfully bound your `TimelineFinished` Event to your custom `TimelineFinished` function.
4. Compile your code. Open **Editor** and navigate to the **Content Browser**. Find your **BP\_TimelineActor** and drag off it into the **Level**. ![image alt text](https://dev.epicgames.com/community/api/documentation/image/28357d14-c481-408c-b8a8-0ca300d76a4f)
5. Press **Play** button. You should see the following message in the **Output Log** window: ![image alt text](https://dev.epicgames.com/community/api/documentation/image/26badab2-7e7c-4fb6-94f0-f372f00d15af)

##### Finished Code

TimelineActor.h

```cpp
#pragma once
	#include "Components/TimelineComponent.h"
	#include "CoreMinimal.h"
	#include "GameFramework/Actor.h"
	#include "TimelineActor.generated.h"

	UCLASS()
	class CPPTIMELINE_API ATimelineActor : public AActor
	{
		GENERATED_BODY()
```

<!-- truncated: 10 of 35 lines --> — see [source](creating-timelines-in-unreal-engine.md)

TimelineActor.cpp

```cpp
#include "TimelineActor.h"

	// Sets default values
	ATimelineActor::ATimelineActor()
	{
		// Set this actor to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
		PrimaryActorTick.bCanEverTick = true;
		ExampleTimelineComp = CreateDefaultSubobject<UTimelineComponent>(TEXT("TimelineComponent"));
	}
```

<!-- truncated: 9 of 31 lines --> — see [source](creating-timelines-in-unreal-engine.md)
