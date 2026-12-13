# Using a Static Camera

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-a-static-camera-in-unreal-engine

> Application Version: 5.8

A how-to guide for using a static camera to blend between player viewpoints.

In this How-to tutorial you will create a static (or fixed) camera angle that is used for the player's perspective during gameplay in a third person example map, and then you will create a trigger volume which will transition your viewpoint to the new static camera once your character overlaps the volume. Upon completing this tutorial, you can take the process used here and apply it to your own game to set up a fixed perspective for a player.

## Creating The Static Camera Actor

### Blueprint

1. Begin by creating a **New > Games > Third Person > Blueprint** project named **StaticCameras**.
2. Click **Add/Import > Blueprints > Blueprint Class**, the **Pick Parent Class** menu will appear. Click the arrow to expand all classes, then search for and select **CameraActor** to create a new Blueprint CameraActor class named **BP\_ExampleCameraActor**. ![pick-parent-class-menu-select-camera-actor](https://dev.epicgames.com/community/api/documentation/image/8adbb73d-3ae2-4d13-8e9a-ec215e5563b2)
3. From the **Content Browser** panel, select and drag the **BP\_ExampleCameraActor** into the Level. ![drag-camera-actor-into-level](https://dev.epicgames.com/community/api/documentation/image/37d9a3a8-4e81-48d0-a31c-8be071fcf177)

### C++

1. Begin by creating a **New > Games > Third Person > C++** project named **StaticCameras**.
2. Launch the **C++ Class Wizard**, enable the checkbox for **Show All Classes**, then type **CameraActor** within the search field to select and create your new **Camera Actor** class named **ExampleCameraActor**. ![New C++ Camera Actor class](https://dev.epicgames.com/community/api/documentation/image/fd83b67a-a0c9-42b5-8059-ee8a02d8ebf9)
3. From the **C++ Class** panel, right click on your **ExampleCamera** and from the dropdown **C++ Class** actions menu select **Create a Blueprint class based on ExampleCameraActor**. Then drag an instance of **BP\_ExampleCameraActor** into the level. ![Place Actor in level](https://dev.epicgames.com/community/api/documentation/image/41cb576c-8114-408e-9a5a-359c4ff9dd80)

## Level Setup

In order to demonstrate the transition of perspectives between the player's camera and the static camera Actor, you will need to set up the scene. You can accomplish this by modifying some of the static mesh geometry from the third person template level.

1. Begin by navigating to the world outliner panel, and shift select the **Floor** and the four **Wall** Static Mesh Actors from the **ArenaGeometry > Arena** folder. ![selecting-floors-and-walls-in-the-world-outliner](https://dev.epicgames.com/community/api/documentation/image/0ecebac2-5c25-46e9-b88c-fc6d87a6e6dd) > [!NOTE] > In the example image above, the four Wall Static Mesh Actors are listed as **Wall6**, **Wall7**, **Wall8**, and **Wall9**.
2. **Alt-click** and drag the **Transform** gizmo to create a duplicate floor and wall setup. [Video: 1_2968boqo](https://dev.epicgames.com/community/api/cms/videos/1_2968boqo/embed.html)
3. This will result in the creation of a second **Floor**, and four additional **Wall** Static Mesh Actors. ![Duplicated walls and floors](https://dev.epicgames.com/community/api/documentation/image/ce5fa026-0299-4984-a901-d1b54d9d88f4) > [!NOTE] > In the example image above, the duplicated floor is labeled Floor2, and the duplicated walls are named **Wall10**, **Wall11**, **Wall12**, and **Wall13**.
4. Move the newly duplicated static meshes to resemble the layout below, a new room duplicating the first but without any contents. ![Overhead view of new room](https://dev.epicgames.com/community/api/documentation/image/1f752c52-ec8e-49d3-a01b-93e7a8251cd2)
5. From the world outliner, select the two walls that connect the two rooms, and set their **X Scale** values to 14. > [!NOTE] > In the example image above, these two walls are labeled **Wall9** and **Wall12**. ![x-scale-value-in-details-panel](https://dev.epicgames.com/community/api/documentation/image/c66e7f67-687f-45a0-90ec-2d1dde3c5428)
6. Select both the connecting walls, then move them using the **Transform** gizmo so that they form a partition between rooms with a gap as shown in the gif below. > [!NOTE] > In the example image above, these two walls are labeled **Wall9** and **Wall10** [Video: 1_a9alwyt9](https://dev.epicgames.com/community/api/cms/videos/1_a9alwyt9/embed.html)
7. Your completed level setup should look similar to the image below, with a second room connected to the first by an opening in the wall. ![Connected rooms](https://dev.epicgames.com/community/api/documentation/image/722667bc-ee28-47e9-b846-ef1468cd1381)

## Camera Perspective Setup

Now that you have completed the level setup, you can place the **BP\_ExampleCameraActor** in the level to get a better idea of the view the player will have once they overlap the trigger volume. You can take a First Person perspective from the Camera's Point of View by locking the **Viewport** to the Camera Actor and entering **Pilot** mode.

1. With the Camera selected in the level, right-click on it, then from the context menu select **Pilot CameraActor**. ![Context menu Pilot CameraActor](https://dev.epicgames.com/community/api/documentation/image/d726af6d-e9d8-4d47-a3d5-e6e98796a186)
2. You can now move around the Viewport using the **WASD** keys while holding the **Left** or **Right Mouse Button** down. While you fly around the level, the Camera's position will move along with your movement allowing you to get an idea of the perspective the camera will take during gameplay.
3. To unlock the Camera, click the **Unlock** button. ![Unlock button](https://dev.epicgames.com/community/api/documentation/image/1c93c882-69f1-4ef9-a5a5-8ae509ddd0e0) The camera will remain where it was positioned when you unlocked it. The icon next to the Unlock button allows you to toggle between showing the in-game camera view or the level editor view.
4. Pilot the Camera into a position looking down on the second room similar to the gif below. [Video: 1_h27hh09q](https://dev.epicgames.com/community/api/cms/videos/1_h27hh09q/embed.html)
5. Your completed camera scene setup should look similar to the image below, with a static camera looking down on the new room along with the original camera following the third-person actor. ![Completed Camera setup](https://dev.epicgames.com/community/api/documentation/image/379516ab-9569-4edc-8f6e-d84afd290289)

## Creating the Overlap Trigger Actor

In this example, the trigger Actor functions as the transition manager between the player's camera view point and the static camera view point, once the player overlaps its box component volume bounds, a transitional blend will occur between the perspectives.

### Blueprint

1. Begin by clicking **Add/Import > Blueprints > Blueprint Class**, and create a new Blueprint Actor class named **BP\_BlendTriggerVolume**.
2. Double click the BP\_BlendTriggerVolume to open its class defaults. From the **Components** tab, click the **Add Component** button and select **Box Collision** to add a new **Box Component** named **OverlapVolume**. ![Adding new Box Collision Component](https://dev.epicgames.com/community/api/documentation/image/5066a794-f12a-4ab7-b34d-0ce5263413b6)
3. From the **My Blueprint** tab, navigate to the variables category and click the **Add (+)** button. Select your new variable and, from the Details panel, change its Variable type to a float and name your variable CameraBlendTime. ![CameraBlendTime variable](https://dev.epicgames.com/community/api/documentation/image/5f0f48f7-7cd9-4b03-8bc9-bb6615716cec)
4. Compile and save your Blueprint. ![Compile button](https://dev.epicgames.com/community/api/documentation/image/37216f64-6e74-4d10-afff-797c1c328948)
5. Re-select your CameraBlendTime variable and set its float value to 1.0f. ![Set variable float value](https://dev.epicgames.com/community/api/documentation/image/b369b7b7-fd12-425d-b084-9b002d5ca957)

#### Creating the On Component Begin Overlap Event

1. From the **Components** tab, select the **OverlapVolume**, navigate to the **Details** panel, scroll down to the **Events** category and click the **Add (+)** button next to the **On Component Begin Overlap** event. ![Select On Component Begin Overlap Event](https://dev.epicgames.com/community/api/documentation/image/095bffdd-380a-4d8a-b349-82590e290b40)
2. Click the **On Component Begin Overlap(OverlapVolume)** node and drag off the execution pin onto the event graph, an **Executable** actions drop down menu will appear. Search for and select **Cast To ThirdPersonCharacter**. ![Executable actions dropdown menu](https://dev.epicgames.com/community/api/documentation/image/950bae74-0be9-4712-8ead-6ab49acf7a12)
3. From the **On Component Begin Overlap** node, click and drag off of the **Other Actor** pin and input it into the **Object** pin of the **Cast To Third PersonCharacter** node. ![Drag off Other Actor pin](https://dev.epicgames.com/community/api/documentation/image/ca96724f-ed09-43e7-88ac-34e628fdcb76)
4. From the **Cast To ThirdPersonCharacter** node, select and drag off the **As Third Person Character** reference pin and from the actions drop down menu, search for and select **Is Valid**. ![Actions dropd down menu Is Valid](https://dev.epicgames.com/community/api/documentation/image/b9c87a05-2e2e-4e2c-9555-b6a9e8e19236)
5. Select and drag from the **Is Valid** node's boolean return value. From the actions menu, search for and select a **Branch** node, then connect the execution pin from the **Cast to ThirdPersonCharacter** node to the Branch node. ![Is Valid connect to Branch](https://dev.epicgames.com/community/api/documentation/image/7f39f168-c5e5-4a47-8a22-4c65f833ae08)
6. From the **Branch** node, click and drag off the **True** pin and, from the actions menu, search and select **Cast to PlayerController**. ![Executable actions Cast to PlayerController](https://dev.epicgames.com/community/api/documentation/image/b57cebd9-5338-44ac-89f9-fd97861be82b)
7. From the **Cast To ThirdPerson Character** node, click and drag off the **As Third Person Character** pin and, from the actions menu, search for and select **Get Controller**. ![Actions menu Get Controller](https://dev.epicgames.com/community/api/documentation/image/0547b46f-9434-4f41-b02c-5ca2af38e9f5)
8. From the **Get Controller Node**, click and drag off of the **Return Value** and connect it to the **Object** pin of your **Cast To PlayerController** node. ![Get Controller Return Value](https://dev.epicgames.com/community/api/documentation/image/f9426b29-c2b4-43f6-882b-54cefcb34f69)
9. From the **CastToPlayerController** node, drag off the **As Player Controller** pin, and repeat the **Is Valid** and **Branch** check described in steps 4 and 5. ![Repeat Is Valid and Branch](https://dev.epicgames.com/community/api/documentation/image/64a8e3a4-83d4-48f5-a701-66c0a8387b3f)
10. Select and drag off the **True** pin of the **Branch** node onto the event graph and, from the actions menu, search for and select **Get Actor Of Class**. ![Actions menu Get Actor Of Class](https://dev.epicgames.com/community/api/documentation/image/6bdf6399-0d65-4451-89e1-748ff7c2e760)
11. From the **Actor Class** pin's **Select Class** drop-down menu, search for and select your **BP\_ExampleCameraActor** class. ![Select your Actor class](https://dev.epicgames.com/community/api/documentation/image/2bb262cf-5595-4dc1-9473-4d67d27ffd63)
12. Navigate to your **Cast To PlayerController** node, click and drag off the **As Player Controller** pin and, from the actions menu, search for and select **Set View Target With Blend**. ![Actions menu Set View Target With Blend](https://dev.epicgames.com/community/api/documentation/image/cdee9987-ddd6-43c4-bca3-89bca78f2f33)
13. From the **Get Actor of Class** node, click and drag the return value pin and plug it into the **New View Target** input pin of the **Set View Target** node, then connect the execution pin. ![Connect nodes](https://dev.epicgames.com/community/api/documentation/image/659578f6-591c-40c6-b43b-36beb40eb92a)
14. Navigate to the **My Blueprint** tab and, from the **Variables** categories, click and drag the **CameraBlendTime** float variable onto the event graph. Then, from the drop-down menu select **Get CameraBlendTime** to get a reference to your variable. ![CameraBlendTime variable added to graph](https://dev.epicgames.com/community/api/documentation/image/9b254357-89b3-40a1-8965-706c8ca399a6)
15. Connect your **Camera Blend Time** variable pin into the **Blend Time** pin from the **Set View Target** node. ![Connect nodes](https://dev.epicgames.com/community/api/documentation/image/45efefbd-fa49-48b4-b80d-12d8c54923c9)
16. Your VolumeTrigger On Component Begin Overlap logic should look as shown in the image below. ![full-volumetrigger-on-component-begin-overlap-logic](https://dev.epicgames.com/community/api/documentation/image/3a7bff9d-7218-4bee-b034-7e5d59c32dbc)

#### Creating the On Component End Overlap Event

The **On Component End Overlap** event will transition your view back to the Player Character's camera when they exit the **OverlapVolume**.

1. Navigate to the **Components** tab and select the **Box** component. Then from the **Details** panel, scroll down to the **Events** category and click the **Add (+)** button next to the **On Component End Overlap** event. ![Add On Component End Overlap event to Box component](https://dev.epicgames.com/community/api/documentation/image/04d707af-161f-4df2-a6f9-ab8baed6da0b)
2. Duplicate the previous logic that you created for your **On Component Begin Overlap Event**, then delete the **Get Actor Of Class** node. ![Delete Get Actor Of Class node](https://dev.epicgames.com/community/api/documentation/image/5b9f2e3a-d136-44cf-baf8-bf548dce42d5)
3. From the **Cast to ThirdPersonCharacter** node, drag off from the **As ThirdPersonCharacter** output pin. ![As ThirdPersonCharacter output pin](https://dev.epicgames.com/community/api/documentation/image/5e4be8ca-6e3e-4d8d-a706-f80ab1d72176)
4. Connect the pin to the **Set View Target with Blend** node's **New View Target** input pin. ![Connect nodes](https://dev.epicgames.com/community/api/documentation/image/678b022f-3856-4069-b587-0bfb389b677f)
5. This logic will transition the camera back to the Third Person character view. ![Full VolumeTrigger On Component End Overlap logic](https://dev.epicgames.com/community/api/documentation/image/576ab6d3-f172-43b9-88ac-7eaa7a5b7b77)

#### Finished Blueprint

##### BP\_BlendTriggerVolume

![Full BP_BlendTriggerVolume Blueprint](https://dev.epicgames.com/community/api/documentation/image/b09d90f1-3985-4c10-8217-87b209733c76)

_Click image to expand._

#### Setting up the Overlap Trigger Actor

Now that you have created your overlap Actor, you will need to place it into the Level and set up its bounds.

1. From the **Content Browser**, drag an instance of your **BP\_BlendTriggerVolume** into the Level. ![Place Volume Actor instance](https://dev.epicgames.com/community/api/documentation/image/2d6be446-e802-465d-889b-2b07eff7d35d)
2. Move the **BP\_BlendTriggerVolume** into the room with your **BP\_ExampleCameraActor** and, from the Details panel, select the box component. Navigate to the **Shape** category and modify the **Box Extent** X, Y, and Z values so the volume will fit your room.
3. From the **Main Editor View**, click the **Play** button to play in the Editor.

### C++

1. Using the **C++ Class Wizard**, create a new Actor class named BlendTriggerVolume. ![New C++ Blend Trigger Volume class](https://dev.epicgames.com/community/api/documentation/image/b0b57448-ca13-417b-aaae-ab111b793d33)
2. Navigate to your `BlendTriggerVolume.h` file, and declare the following code in your **class definition**. ```cpp protected: //Collision Bounds of the Actor Volume UPROPERTY(EditAnywhere, BlueprintReadWrite) class UBoxComponent* OverlapVolume; //Camera Actor which the Actor Volume blends to UPROPERTY(EditAnywhere, BlueprintReadWrite) TSubclassOf<ACameraActor> CameraToFind; ``` <!-- truncated: 10 of 18 lines --> — see [source](using-a-static-camera-in-unreal-engine.md)
3. Next, navigate to your `BlendTriggerVolume.cpp` file to set up your constructor and box component overlap methods. Declare the following include class libraries. ```cpp `#include "Components/BoxComponent.h"` `#include "StaticCamerasCharacter.h"` `#include "Camera/CameraActor.h"` `#include "Runtime/Engine/Classes/Kismet/GameplayStatics.h"` ```
4. In the constructor **ABlendTriggerVolume::ABlendTriggerVolume**, declare the following code. ```cpp ABlendTriggerVolume::ABlendTriggerVolume() { //Create box component default components OverlapVolume = CreateDefaultSubobject<UBoxComponent>(TEXT("CameraProximityVolume")); //Set the box component attachment to the root component. OverlapVolume->SetupAttachment(RootComponent); } ```
5. Next, implement your `NotifyActorBeginOverlap` and `NotifyActorEndOverlap` class methods: ```cpp void ABlendTriggerVolume::NotifyActorBeginOverlap(AActor* OtherActor){ //Cast check to see if overlapped Actor is Third Person Player Character if (AStaticCamerasCharacter* PlayerCharacterCheck = Cast<AStaticCamerasCharacter>(OtherActor)) { //Cast to Player Character's PlayerController if (APlayerController* PlayerCharacterController = Cast<APlayerController>(PlayerCharacterCheck->GetController())) { ``` <!-- truncated: 10 of 35 lines --> — see [source](using-a-static-camera-in-unreal-engine.md)
6. **Compile** your code.

#### Finished Code

##### BlendTriggerVolume.h

```cpp
#pragma once

	#include "CoreMinimal.h"
	#include "GameFramework/Actor.h"
	#include "BlendTriggerVolume.generated.h"

	UCLASS()
	class STATICCAMERAS_API ABlendTriggerVolume : public AActor
	{
		GENERATED_BODY()
```

<!-- truncated: 10 of 35 lines --> — see [source](using-a-static-camera-in-unreal-engine.md)

##### BlendTriggerVolume.cpp

```cpp
#include "BlendTriggerVolume.h"
	#include "Components/BoxComponent.h"
	#include "StaticCamerasCharacter.h"
	#include "Camera/CameraActor.h"
	#include "Runtime/Engine/Classes/Kismet/GameplayStatics.h"

	// Sets default values
	ABlendTriggerVolume::ABlendTriggerVolume()
	{
```

<!-- truncated: 9 of 66 lines --> — see [source](using-a-static-camera-in-unreal-engine.md)

#### Setting up the Overlap Trigger Actor

Now that you have created your overlap Actor, you will need to place it into the level and set up its bounds.

1. Begin by navigating to your **C++ Classes** folder, right-click on your **BlendTriggerVolume** class, select **Create Blueprint Class based on BlendTriggerVolume**, then name your **Blueprint Actor** **BP\_BlendTriggerVolume**. ![Create Blueprint class](https://dev.epicgames.com/community/api/documentation/image/7ae1d43b-9e30-4821-a019-4ba4f5463dba)
2. From the class defaults, navigate to **Camera To Find** in the **Details** panel, open the drop down menu, then select **BP\_ExampleCameraActor**. ![Finding the camera](https://dev.epicgames.com/community/api/documentation/image/4c4cc794-8fe1-4f20-8404-278eeb8de8ec)
3. Optionally, you can change the default blend time for this Blueprint without having to go back into the source code, or affecting other Blueprints with the same inherited parent class. ![Change default Blend time](https://dev.epicgames.com/community/api/documentation/image/d3e00370-39f3-4996-9280-13c8d97170c1)
4. **Compile** and **Save**. ![Compile button](https://dev.epicgames.com/community/api/documentation/image/8bcedc39-47eb-4505-ab26-27407e4c8a6c)
5. From the **Content Browser**, drag an instance of **BP\_BlendTriggerVolume** into the level. ![Place Volume actor](https://dev.epicgames.com/community/api/documentation/image/b86cec6a-0061-4a92-bf7c-d48e26cc1236)
6. Move the **BP\_BlendTriggerVolume** into the room with your **BP\_ExampleCameraActor**, and from the **Details** panel select the box component. Navigate to the **Shape** category and modify the **Box Extent** X, Y, and Z values so the volume will fit your room. ![Adjust Volume actor to fit room](https://dev.epicgames.com/community/api/documentation/image/55f3e960-a289-404d-8943-ed813a1a349f)
7. From the **Main Editor View**, click the **Play** button to play in the Editor.

## End Result

When the game starts, the player controls their character's movement using **WASD**. Upon overlapping the **BP\_BlendTriggerVolume** the camera view is assigned to the **Camera Actor** that you have created and placed in your level, and the view will switch to an overhead shot of the player-controlled character.

[Video: 1_eg6n8jtj](https://dev.epicgames.com/community/api/cms/videos/1_eg6n8jtj/embed.html)

You may have noticed that the view is Widescreen; you can disable this by un-checking the **Constrain Aspect Ratio** option inside the **Details** panel for the Camera Actor.

![Constrain Aspect Ratio checkbox](https://dev.epicgames.com/community/api/documentation/image/cbdeeda9-acff-481e-a05f-17e80f7e8912)
