# Event Dispatchers and Delegates Quick Start Guide

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/event-dispatchers-and-delegates-quick-start-guide-in-unreal-engine

> Application Version: 5.8

Quick Start for the Event Dispatcher and Delegate communication method.

### Blueprint

#### Overview

Event Dispatchers are an Actor communication method where one Actor dispatches an event and other Actors that are listening to that event are notified.

Using this method, the notifying Actor creates an **Event Dispatcher** to which the listening Actors subscribe. This communication method uses a one to many relationship, where the working Actor triggers the Event Dispatcher and many listening Actors are notified.

#### Goals

In this Quick Start guide, you will learn how to use Event Dispatchers to create an **OnBossDied** event that will trigger on two Actors in your Level.

#### Objectives

- Create the **BossDied** Actor that will create the Event Dispatcher.
- Create a door Actor that will bind to the **OnBossDied** event.
- Modify the **Blueprint\_Effect\_Explosion** Blueprint to bind to the **OnBossDied** event.

#### 1 - Required Setup

1. In the **New Project Categories** section of the menu, select **Games** and click **Next**. ![Image](https://dev.epicgames.com/community/api/documentation/image/b96d39a7-4069-4b8a-a5b9-1248c0038ea4)
2. Select the **Third Person** template and click **Next**. ![Image](https://dev.epicgames.com/community/api/documentation/image/1a907c18-45b2-4485-bf22-2848c8a7f194)
3. Select the **Blueprint** and **With Starter Content** options and click **Create Project**. ![Image](https://dev.epicgames.com/community/api/documentation/image/8fd9e1be-5f26-4f25-93e0-aa1dc89b9700)

##### Section Results

You have created a new Third Person project and are now ready to learn about Event Dispatchers.

#### 2 - Creating the OnBossDied Event

1. Right-click the **Content Browser** and click **Blueprint Class** under the **Create Basic Asset** section. ![Image](https://dev.epicgames.com/community/api/documentation/image/97e2abed-ec45-47ef-b467-1cc0ad0f4fa0)
2. Select **Actor** class as your Parent Class and name the Blueprint **BP\_BossDied**. ![Image](https://dev.epicgames.com/community/api/documentation/image/14efa038-7c93-4f66-8a24-4a2ff588d0c6) ![Image](https://dev.epicgames.com/community/api/documentation/image/a6f331e0-791b-4438-ba07-66a4d5d82098)
3. Open **BP\_BossDied** in the Blueprint editor and from the **Viewport**, click the **Add Component** button then search for and select **Box Collision**. ![Image](https://dev.epicgames.com/community/api/documentation/image/f160f2b7-8d00-42c6-a74f-c22ac3ab6bbd)
4. With the **Box** collision selected, change the scale to X = **4**, Y = **4**, and Z = **2**. ![Image](https://dev.epicgames.com/community/api/documentation/image/bef7901c-afb0-48c3-84ef-41063614b1eb)
5. With the **Box** collision selected, go to the **Rendering** section of the **Details** panel and deselect the **Hidden in Game checkbox**. This will display the collision box during gameplay. ![Image](https://dev.epicgames.com/community/api/documentation/image/5dc3259c-5a9b-44e5-ae30-d32bf5035f20)
6. Right-click the **Box** collision and select **Add OnComponentBeginOverlap**. You will see the node added to the **Event Graph**. ![Image](https://dev.epicgames.com/community/api/documentation/image/a323c1f9-1f6e-419d-a59f-d7dd85471d0a)
7. From the **My Blueprint** panel on the left, navigate to the **Event Dispatchers** section and click **+ Add New** to add a new event. Name this event **OnBossDied**. ![Image](https://dev.epicgames.com/community/api/documentation/image/55a3fe3b-26ad-4c84-95d4-36ccbf076c17)
8. Drag **OnBossDied** to the **Event Graph** and select **Call** to add the node. ![Image](https://dev.epicgames.com/community/api/documentation/image/ba7324dc-4cca-43f1-a7e0-3d0fb6d1f7be)
9. Connect the **On Component Begin Overlap** node to the **Call OnBossDied** node. **Compile** and **Save** the Blueprint. ![Image](https://dev.epicgames.com/community/api/documentation/image/5192e278-c237-4dba-9b10-21c3b36140fb)
10. Drag the **BP\_BossDied** Blueprint into the Level. ![Image](https://dev.epicgames.com/community/api/documentation/image/e747b5f8-06cc-476b-a58c-dac30d9fe367)

##### Section Results

In this section you created the **BP\_BossDied** Actor to simulate what would happen if a boss character died in your game. In this Actor you created the **OnBossDied** Event Dispatcher which will be used to signal to other Actors when this event is triggered.

#### 3 - Creating an Interactive Door

1. Right-click the **Content Browser** and click **Blueprint Class** under the **Create Basic Asset** section. ![Image](https://dev.epicgames.com/community/api/documentation/image/c040c4f9-7345-4dae-9d34-9aadcb3df7db)
2. Select the **Actor** class as your Parent Class and name the Blueprint **BP\_BossDoor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/7aaa33cb-9a81-4fe1-9ee5-49f06a2862a2)
3. Open **BP\_BossDoor** and from the **Viewport** click the **Add Component** dropdown then search for and select **Static Mesh**. Name the component **Frame**. ![Image](https://dev.epicgames.com/community/api/documentation/image/637ef1f9-0910-46ba-8360-0168032dcf3c)
4. Add another **Static Mesh** component and name it **Door**.
5. Select the **Frame** component and from the **Details** panel click the **Static Mesh** dropdown then search for and select **SM\_DoorFrame**. ![Image](https://dev.epicgames.com/community/api/documentation/image/9e88895e-655d-41e2-9e4f-e957f1e8d2c5)
6. Repeat the step above for the **Door** component and add the **SM\_Door** static mesh.
7. With the **Door** component still selected, set the **Y** location to 45 as seen below. You should see the door aligned with the frame. ![Image](https://dev.epicgames.com/community/api/documentation/image/57acc793-5b56-48ff-be65-ce284efe0f58) ![Image](https://dev.epicgames.com/community/api/documentation/image/8e36368f-1475-40f2-bf2b-298b8107d8f1)
8. Right-click the **Event Graph** then search for and select **Add Custom Event**. Name the event **OpenDoor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/004a514d-f09a-4065-a11d-eb8c0acdeff7)
9. Drag from the **OpenDoor** event then search for and select **Add Timeline**. Name the Timeline **TM\_Door**. ![Image](https://dev.epicgames.com/community/api/documentation/image/1af33987-f4d4-4bb2-9c42-071415808a45)
10. Double-click **TM\_Door** to open it. Click on the **Add Float Curve** button to add a Float Track and name it **Alpha**. Set the length to **1.0**. ![Image](https://dev.epicgames.com/community/api/documentation/image/d1a3dd71-182b-4dee-8fda-bc4c7c0567b4)
11. Right-click the graph and select **Add key to CurveFloat\_1** to add a new point. Set the **Time** and **Value** to **0.0**. ![Image](https://dev.epicgames.com/community/api/documentation/image/11501c32-3705-43f2-a5a8-45163db7ade6) ![Image](https://dev.epicgames.com/community/api/documentation/image/b4916dbc-798f-4c3f-8e05-51a8b40772d7)
12. Repeat the steps above to add another point with **Time** and **Value** set to **1.0**.
13. Go back to the **Event Graph** and drag the **Door** Static Mesh component into the **Event Graph** to create a node. Drag from the **Door** node then search for and select **SetRelativeRotation**. ![Image](https://dev.epicgames.com/community/api/documentation/image/4afcbe96-3e74-4259-80b5-6ce15d10ff76)
14. Connect the **Update** pin from **TM\_Door** to the **SetRelativeRotation** node. Right-click the **New Rotation** pin and select **Split Struct Pin**. ![Image](https://dev.epicgames.com/community/api/documentation/image/4fa724bf-e206-493d-90c3-9603bfdf413e)
15. Right-click the **Event Graph** then search for and select **Lerp Float**. Connect the **Return Value** to the **Yaw** pin on the **SetRelativeRotation** node. Connect the **Alpha** pin from **TM\_Door** to the **Alpha** pin on the **Lerp** node. Lastly, set the value of **B** to **90.0** as shown below. ![Image](https://dev.epicgames.com/community/api/documentation/image/25185eae-68da-49e7-b474-9006cccc8daa)
16. Add a new variable by clicking the **+ button** next to the **Variable** section. Name the variable **BossDiedReference**. ![Image](https://dev.epicgames.com/community/api/documentation/image/181e9dfb-1d74-4f6d-9b95-45729d03d8eb)
17. On the **Details** panel click the **Variable Type** dropdown then search for and select the **Object Reference** of **BP\_BossDied**. Check the **Instance Editable** checkbox. ![Image](https://dev.epicgames.com/community/api/documentation/image/5e4340c7-6aa4-4f38-a50f-9933d3bbeda6) ![Image](https://dev.epicgames.com/community/api/documentation/image/a9dbb02a-be9d-44da-b1e1-37fa0c9abf7f)
18. Drag **BossDiedReference** to the **Event Graph** and select **Get BossDiedRerence**. From the node, drag then search for and select **Bind Event to On Boss Died**. ![Image](https://dev.epicgames.com/community/api/documentation/image/38f72e1e-0213-4b4c-87d1-edf084cb1fdb)
19. From the red **Event** pin of **Bind Event to On Boss Died,** drag then search for and select **Add Custom Event**. Name the event **BossDied**. ![Image](https://dev.epicgames.com/community/api/documentation/image/439a375a-8494-4308-b7d1-c36fa21e2339)
20. From the **BossDied** event node, drag then search for and select **Open Door**. Connect **Event Begin Play** to the **Bind Event to On Boss Died** node as seen below. ![Image](https://dev.epicgames.com/community/api/documentation/image/7732abbd-7abf-4f0e-9aca-5abe8d9376a1)
21. **Compile** and **Save** the Blueprint.

##### Section Results

In this section you created an interactive door Actor that binds to the **On Boss Died** Event Dispatcher found in the **BP\_BossDied** Actor. This binding occurs on Begin Play, but is executed at runtime whenever this event is triggered by **BP\_BossDied**.

#### 4 - Creating an Interactive Explosion

1. Go to **Starter Content > Blueprints** and select **Blueprint\_Effect\_Explosion**. Drag it into your gameplay folder and select **Copy Here**. ![Image](https://dev.epicgames.com/community/api/documentation/image/b2abeba6-068b-4d89-b501-31232179856b) ![Image](https://dev.epicgames.com/community/api/documentation/image/fbcf70a4-914a-4b23-9a92-50f8a1f2e08c)
2. Open **Blueprint\_Effect\_Explosion** in the Blueprint editor. From the **Viewport**, select the **P\_Explosion** component and on the **Details** panel go to the **Activation** section and disable **Auto Activate**. ![Image](https://dev.epicgames.com/community/api/documentation/image/5e92bc8f-a2be-457d-ab15-086faa358e74)
3. Repeat the step above for the **Explosion Audio** component.
4. Add a new variable by clicking the **+ button** next to the **Variable** section. Name the variable **BossDiedReference**. ![Image](https://dev.epicgames.com/community/api/documentation/image/445546c3-e820-468b-aefc-d1f573d0e1a6)
5. From the **Details** panel click the **Variable Type** dropdown then search for and select the **Object Reference** of **BP\_BossDied**. Check the **Instance Editable** checkbox. ![Image](https://dev.epicgames.com/community/api/documentation/image/d7376324-ad3e-493f-bd07-50a8938a42ac) ![Image](https://dev.epicgames.com/community/api/documentation/image/915caf96-60f5-4a7c-9afe-677a4df81091)
6. From the **Event Graph** right-click then search for and select **Event Begin Play**.
7. Drag **BossDiedReference** to the **Event Graph** and select **Get BossDiedReference**. From the node, drag then search for and select **Assign On Boss Died**. Name the custom event **BossDied**. ![Image](https://dev.epicgames.com/community/api/documentation/image/96acc1ad-0e56-4db3-9548-b5f470511ec3)
8. Connect **Event Begin Play** to the **Bind Event to Boss Died** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/2e834499-24de-476b-970d-955fb6c43fad) > [!NOTE] > When you select the Assign option for the Event Dispatcher, a binding will be created as well as a custom event.
9. Drag the **P\_Explosion** and **Explosion Audio** components to the **Event Graph**. Drag from **P\_Explosion** then search for and select **Activate**. Connect **Explosion Sound** to the **Target** pin of the **Activate** node.
10. Connect the **BossDied** event node to the **Activate** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/c437f750-ca77-4fd7-a2cd-59464587dfad)
11. **Compile** and **Save** the Blueprint.

##### Section Results

In this section you modified **Blueprint\_Effect\_Explosion** to activate when the **OnBossDied** event is executed.

#### 5 - Testing the Event Dispatcher

1. Drag the **BP\_BossDoor** Actor into your Level. Go to the **Details** panel and click the **Boss Reference Died** dropdown then search for and select **BP\_BossDied**. ![Image](https://dev.epicgames.com/community/api/documentation/image/61cdc8a9-2db8-4d72-8e14-97725276c74d) ![Image](https://dev.epicgames.com/community/api/documentation/image/8095e28e-0fe7-4d22-b3bc-890b3a9c9d52)
2. Drag several instances of **Blueprint\_Effect\_Explosion** into your Level. Go to the **Details** panel and click the **Boss Reference Died** dropdown then search for and select **BP\_BossDied**. ![Image](https://dev.epicgames.com/community/api/documentation/image/b2ab2be4-88b1-4446-aafa-a35fcfeeef3d) ![Image](https://dev.epicgames.com/community/api/documentation/image/ffca2bb4-f3ed-4054-bcd1-c8264ae6e5e8)
3. Press **Play** and walk over the **BP\_BossDied** trigger to simulate your boss dying in the game. ![Image](https://dev.epicgames.com/community/api/documentation/image/7c771974-56e4-4207-b279-48b95f20dd46)

##### Section Results

In this section you tested the **BP\_BossDoor** and **Blueprint\_Effect\_Explosion** Actors in the Level. You confirmed that each Actor responds to the **OnBossDied** event when the **BP\_BossDied** Actor triggers it.

In this guide you learned how to use Event Dispatchers to communicate between one working Actor to many target Actors. You also learned how to create Event Dispatchers and how to bind Actors to the event in order to trigger specific functionality.

#### Next Steps

Now that you know how to use Event Dispatchers, take a look at the other types of communication referenced in the  documentation page.

### C++

#### Overview

Delegates can call methods in Actor class Blueprints in a type-safe way. A delegate can be bound dynamically to form a communication where one Actor triggers an event on another Actor that is listening to be notified for that event.

> [!NOTE]
> See [Delegates](delegates-and-lambda-functions-in-unreal-engine.md) for additional documentation.

#### Goals

In this Quick Start guide, you will learn how to use Delegates to create an **OnBossDied** event that will trigger two Actor class Blueprints in your Level.

#### Objectives

- Create the **Boss** Actor that will contain an OnBossDied Delegate.
- Create an interactive door Actor with a timeline component that will bind to the **OnBossDied** event.

#### 1 - Required Setup

1. In the **New Project Categories** section of the menu, select **Games** and click **Next**. ![Image](https://dev.epicgames.com/community/api/documentation/image/afaded5c-e4c7-4c19-8263-90ef9dd8249f)
2. Select the **Third Person** template and click **Next**. ![Image](https://dev.epicgames.com/community/api/documentation/image/5121fa66-9c55-4822-80b4-8ead407b17b4)
3. Select the **C++** and **With Starter Content** options and click **Create Project**. ![Image](https://dev.epicgames.com/community/api/documentation/image/5474c94a-4404-4a16-86e9-134d02d887ba)

##### Section Results

You have created a new C++ Third Person project and are now ready to learn about Delegates.

#### 2 - Creating the Boss Actor and OnBossDied Delegate

1. From the [C++ Class Wizard](using-the-cplusplus-class-wizard-in-unreal-engine.md), create a new Actor class named BossActor. ![Image](https://dev.epicgames.com/community/api/documentation/image/bd6733d4-fa27-488d-ba1a-8c1c5ebc9866)
2. Navigate to your **BossActor.h**. Underneath your library includes, declare the following Delegate. ```cpp DECLARE_DELEGATE(FOnBossDiedDelegate); ```
3. In your class defaults, declare the following ```cpp protected: UFUNCTION() void HandleBossDiedEvent(); UPROPERTY(EditInstanceOnly, BlueprintReadWrite) class UBoxComponent* BoxComp; virtual void NotifyActorBeginOverlap(AActor* OtherActor); public: FOnBossDiedDelegate OnBossDied; ```
4. Navigate to your BossActor.cpp and add the following class library. ```cpp #include "Components/BoxComponent.h" ```
5. Implement the following class definitions. ```cpp ABossActor::ABossActor() { BoxComp = CreateDefaultSubobject<UBoxComponent>(TEXT("BoxComp")); BoxComp->SetBoxExtent(FVector(128, 128, 64)); BoxComp->SetVisibility(true); } void ABossActor::HandleBossDiedEvent() { OnBossDied.ExecuteIfBound(); ``` <!-- truncated: 10 of 16 lines --> — see [source](event-dispatchers-and-delegates-quick-start-guide-in-unreal-engine.md)
6. **Compile** your code.
7. From the **C++ Classes folder**, right-click your **BossActor**, then from the **C++ Class Actions** dropdown menu, select **Create Blueprint class based on BossActor**. Name your Blueprint class **BP\_BossActor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/73a42edd-65cd-4612-9436-4c1e129707ec)
8. Drag an instance of your **BossActor** into the Level. ![Image](https://dev.epicgames.com/community/api/documentation/image/f23b989f-68df-42b4-a931-98db32a7549b)

#### Finished Code

BossActor.h

```cpp
#pragma once
	#include "CoreMinimal.h"
	#include "GameFramework/Actor.h"
	#include "BossActor.generated.h"

	DECLARE_DELEGATE(FOnBossDiedDelegate);
	UCLASS()

	class BPCOMMUNICATION_API ABossActor : public AActor
	{
```

<!-- truncated: 10 of 33 lines --> — see [source](event-dispatchers-and-delegates-quick-start-guide-in-unreal-engine.md)

**BossActor.cpp**

```cpp
#include "BossActor.h"
	#include "Components/BoxComponent.h"
	#include "BPCommunicationGameMode.h"

	// Sets default values
	ABossActor::ABossActor()
	{
		// Set this actor to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
		PrimaryActorTick.bCanEverTick = true;
		BoxComp = CreateDefaultSubobject<UBoxComponent>(TEXT("BoxComp"));
```

<!-- truncated: 10 of 35 lines --> — see [source](event-dispatchers-and-delegates-quick-start-guide-in-unreal-engine.md)

##### Section Results

In this section you created the **BossActor** class, which contains a Box Component, and Delegate for a **OnBossDied** event, which will be used to signal other Actor classes when the event has been executed.

#### 3 - Creating an Interactive Door

1. From the **C++ Class Wizard**, create a new **Actor** class named **DoorActor.**
2. Navigate to your DoorActor.h file and declare the following include: ```cpp #include "Components/TimelineComponent.h" ```
3. Then declare the following class definitions. ```cpp // Variable to hold the Curve asset UPROPERTY(EditInstanceOnly) UCurveFloat* DoorTimelineFloatCurve; protected: void BossDiedEventFunction(); UPROPERTY(EditInstanceOnly,BlueprintReadWrite) class ABossActor* BossActorReference; ``` <!-- truncated: 10 of 26 lines --> — see [source](event-dispatchers-and-delegates-quick-start-guide-in-unreal-engine.md)
4. Inside of **DoorActor.cpp** declare the following class library. ```cpp #include "BossActor.h" ```
5. Implement the following class definitions. ```cpp ADoorActor::ADoorActor() { //Create our Default Components DoorFrame = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("DoorFrameMesh")); Door = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("DoorMesh")); DoorTimelineComp = CreateDefaultSubobject<UTimelineComponent>(TEXT("DoorTimelineComp")); //Setup our Attachments DoorFrame->SetupAttachment(RootComponent); Door->AttachToComponent(DoorFrame, FAttachmentTransformRules::KeepRelativeTransform); ``` <!-- truncated: 10 of 44 lines --> — see [source](event-dispatchers-and-delegates-quick-start-guide-in-unreal-engine.md)
6. Compile your code.
7. From the **Content Browser**, select **Add/Import** > **Miscellaneous** > **Curve.** ![Image](https://dev.epicgames.com/community/api/documentation/image/f454d363-cc53-4c4f-b197-2c7ca44d75bb)
8. Select **CurveFloat** and name your CurveFloat asset **DoorCurveFloat,** then double-click your DoorCurveFloat asset. Add two keys to your Float Curve and give one key the time-value (0,0), and the other key the time-value of (4,90). ![Image](https://dev.epicgames.com/community/api/documentation/image/5fe1c406-d6d5-4f1e-a15f-83ac10fb6589)
9. Shift-click to select both your keys, and set them to **Auto Cubic interpolation**, then save your Curve. ![Image](https://dev.epicgames.com/community/api/documentation/image/2af275a4-aecf-4394-98e6-4e36472b57eb)
10. Save your DoorCurveFloat.
11. From the Content Browser, navigate to your **C++ Classes folder**, right-click your DoorActor class, then select **Create Blueprint Class based on Door Actor**. Name your Blueprint Actor **Bp\_DoorActor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/39ec4b94-1365-4e97-873f-d552e6470ee4)
12. Inside **BP\_DoorActor**'s **class defaults**, find the **Components** tab, and select the **DoorFrame** **Static Mesh component**, navigate to the **Details** panel and change the Static Mesh to **SM\_DoorFrame**. ![Image](https://dev.epicgames.com/community/api/documentation/image/a339f756-8ac7-48df-bede-fceef4a68c31)
13. Next, from the Components tab, select the DoorMesh component. Navigate to the Details panel and change the static mesh to **SM\_Door**. ![Image](https://dev.epicgames.com/community/api/documentation/image/3376b638-02ca-45a7-a15d-b2c0c3ddb746)
14. From the Details panel, select DoorCurveFloat from the Door Timeline Float Curve dropdown menu. ![Image](https://dev.epicgames.com/community/api/documentation/image/abc57df7-0f55-4aae-ac4e-459400d97fa3)
15. Compile and save your Blueprint.

#### Finished Code

DoorActor.h

```cpp
#include "CoreMinimal.h"
	#include "GameFramework/Actor.h"
	#include "Components/TimelineComponent.h"
	#include "DoorActor.generated.h"

	UCLASS()
	class BPCOMMUNICATION_API ADoorActor : public AActor
	{
		GENERATED_BODY()
```

<!-- truncated: 9 of 46 lines --> — see [source](event-dispatchers-and-delegates-quick-start-guide-in-unreal-engine.md)

DoorActor.cpp

```cpp
#include "DoorActor.h"
	#include "BossActor.h"

	// Sets default values
	ADoorActor::ADoorActor()
	{
		// Set this actor to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
		PrimaryActorTick.bCanEverTick = true;

		//Create our Default Components
```

<!-- truncated: 10 of 56 lines --> — see [source](event-dispatchers-and-delegates-quick-start-guide-in-unreal-engine.md)

##### Section Results

In this section you created an interactive **DoorActor** that binds to the **OnBossDied** Event Dispatcher found in the **BossActor** class. This binding occurs in Begin Play, but is executed at runtime whenever this event is triggered by an overlap in BossActor's **Box Component**.

#### 5 - Testing the Event Dispatcher

1. Drag the **BP\_Door** Blueprint into your Level. Go to the **Details** panel and click the **Boss Reference Died** dropdown and search for and select **BP\_BossDied**. ![Image](https://dev.epicgames.com/community/api/documentation/image/7cfc0642-f3a1-4c0a-8e74-9ea2da10bade)
2. With your Bp\_DoorActor selected, navigate to the **Details** panel, click the **Boss Actor Reference** dropdown arrow, then search for and select **BP\_BossActpr**.
3. Press Play and walk over the **BP\_BossActor** trigger to simulate your boss dying in the game. ![Image](https://dev.epicgames.com/community/api/documentation/image/ecfe4be0-dfc6-4cde-9799-0abd0abf464f)

##### Section Results

In this section you tested the **BP\_DoorActor** in the Level. You confirmed that the Actor responds to the **OnBossDied** event when the **BP\_BossActor's Box Component** overlaps with another Actor to trigger the Delegate.

In this guide you learned how to use Delegates to communicate between multiple Actor class Blueprints.

#### Next Steps

Now that you know how to use Delegates, take a look at the other communication types referenced in the  documentation page.
