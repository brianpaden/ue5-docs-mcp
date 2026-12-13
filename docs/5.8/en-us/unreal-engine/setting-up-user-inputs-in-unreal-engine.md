# Setting Up Inputs

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-user-inputs-in-unreal-engine

> Application Version: 5.8

How to set up user input

In this tutorial, you will create a [Character](characters-in-unreal-engine.md) and set it up to receive input, then assign the character to a [GameMode](game-mode-and-game-state-in-unreal-engine.md) so that it is the default pawn during gameplay. After you create your Character, you will define how it reacts to Player Input.

> [!NOTE]
> Unreal Engine provides for more complex Input mappings for a variety of project types. Refer to [Enhanced Input](enhanced-input-in-unreal-engine.md) for additional documentation.

## Project Setup

### Blueprint

1. Create a new **Games** > **Blank > Blueprint** project named "**SettingUpInput**".
2. From the Editor, navigate to **Edit** > **Project Settings** > **Input > Bindings**. ![project-settings](https://dev.epicgames.com/community/api/documentation/image/3cd64c4a-077c-41c9-a071-0dfe5a28a297)

### C++

1. Create a new **Games** > **Blank > C++** project named "**SettingUpInput**".
2. In the **Editor**, navigate to **Edit** > **Project Settings** > **Input > Bindings**.

![project-settings](https://dev.epicgames.com/community/api/documentation/image/a4a03478-a6b7-4f7e-b021-687fb91586ba)

### Action and Axis Mapping Setup

Defining Input is done through user-defined **Bindings** of **Action** and **Axis Mappings**. Both mappings provide a mechanism to conveniently map keys and axes to input behaviors by inserting a layer of indirection between the input behavior and the keys that invoke it.

Action Mappings are for key presses and releases, while Axis Mappings allow for inputs that have a continuous range. Once you have defined your Mappings, you can then bind them to behaviors in Blueprints or C++.

1. Click **Add**(**+**) next to **Action Mappings** to create a new Action named **Jump.** ![action-mapping-jump](https://dev.epicgames.com/community/api/documentation/image/6aefaa11-03f0-42b4-a3de-857c256993c8)
2. From either the drop down arrow(1) or the **Select Key Value** button(2), search for and select the **Space Bar** key value. ![key-map-select](https://dev.epicgames.com/community/api/documentation/image/d080bb48-d634-4378-9a3d-b7417e9420d5)
3. Navigate to the **Axis mappings** and click **Add**(**+**) to create the following **Axis Mapping** names, **Key** values,and **Scale** values: | Axis Mapping Name | Key Value | Scale Value | | --- | --- | --- | | MoveForward | W | 1.0 | | | S | -1.0 | | MoveRight | A | -1.0 | | | D | 1.0 | | Turn | Mouse X | 1.0 | | LookUp | Mouse Y | -1.0 | ![input-settings](https://dev.epicgames.com/community/api/documentation/image/438d3f70-f0ba-4f90-9611-a7715c12f839)

## Creating the Example Character

### Blueprint

A [Character](characters-in-unreal-engine.md) is a special type of **Pawn** that has the ability to walk around. Characters extend from the Pawn class, and inherit similar properties such as physical representation of a player or AI entity within the world.

> [!NOTE]
> Refer to the [Pawn](pawn-in-unreal-engine.md) and [Input](input-in-unreal-engine.md) pages for additional documentation.

1. From the **Content Drawer**, Click **Add**(**+**), then from the **Pick Parent Class** menu choose **Character** as your parent class. ![blueprint-choose-parent-class](https://dev.epicgames.com/community/api/documentation/image/d0acfd45-5d3c-4b5b-aa9b-0718303d8daa)
2. Name your Blueprint **BP\_ExampleCharacter**, and double-click it to open its class defaults.

### C++

A [Character](characters-in-unreal-engine.md) is a special type of **Pawn** that has the ability to walk around. Characters extend from the Pawn class, and inherit similar properties such as physical representation of a player or AI entity within the world.

> [!NOTE]
> Refer to the [Pawn](pawn-in-unreal-engine.md) and [Input](input-in-unreal-engine.md) pages for additional documentation.

1. From the **Content Drawer**, navigate to the **C++ classes** folder, right-click and select **New C++ Class**, then choose **Character** as your parent class. ![choose-parent-class](https://dev.epicgames.com/community/api/documentation/image/4f9c1a27-938e-4fdc-9e06-01a0fca73399)
2. Name your character class "**ExampleCharacter**", then click **Create Class**. ![name-your-new-character](https://dev.epicgames.com/community/api/documentation/image/2e109cdc-017a-4d7c-a1d3-2bc4e1c17d45)

### Creating the SpringArm and Camera Components

### Blueprint

###### Creating the SpringArm and Camera Components

When the **Camera** and **SpringArm Components** are used together, they provide functionality for a third-person perspective that can dynamically adjust to your game world. The camera component contains a camera that represents the player's point of view or how the player sees the world. The SpringArm component is used as a "camera boom" to keep the camera for a player from colliding into the world.

1. In the **Components** tab, click **Add(+)**, then from the drop down search for and select **Spring Arm**. Rename your Spring Arm component **CameraBoom**. ![add-spring-arm-component](https://dev.epicgames.com/community/api/documentation/image/76c51955-ffdd-4bf9-a5f2-42f30576c72f)
2. Repeat step 1, but search for and select the **Camera**. Rename your Camera component **FollowCamera**. ![add-follow-camera](https://dev.epicgames.com/community/api/documentation/image/6202ca5d-6140-4d6f-9bb2-fe152a805153)
3. From the **Components** tab, drag your **FollowCamera** onto the **CameraBoom** to attach it. ![attaching-the-follow-camera](https://dev.epicgames.com/community/api/documentation/image/3038ad50-283a-4509-90b8-eab83be0ba60)
4. Select the CameraBoom in the Components tab, then navigate to the **Details** > **Camera Settings** and click the checkbox to enable the **Use Pawn Control Rotation** variable. When enabled, the Camera parent uses the view / control rotation of the pawn (**ExampleCharacter**). ![using-pawn-control-rotation](https://dev.epicgames.com/community/api/documentation/image/87aa7f66-0b20-4b2b-91fb-72032abaf95c) > [!NOTE] > For additional Spring arm and Camera settings that you could use for your Character's perspective. Refer to the [Using Cameras](using-cameras-in-unreal-engine.md) documentation
5. **Compile** and **Save**. ![compile-and-save](https://dev.epicgames.com/community/api/documentation/image/1b1e34d0-2094-41cb-a8d5-d1c1aa3eccf8)

### C++

When the **Camera** and **SpringArm Components** are used together, they provide functionality for a third-person perspective that can dynamically adjust to your game world. The camera component contains a camera that represents the player's point of view or how the player sees the world. The SpringArm component is used as a "camera boom" to keep the camera for a player from colliding into the world.

1. In your code editor, navigate to ExampleCharacter.h**.** In the **Class defaults,** declare the following classes. ```cpp protected: UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "Components") class USpringArmComponent* CameraBoom; UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "Components") class UCameraComponent* FollowCamera; | ``` > [!NOTE] > [UProperty Specifiers](unreal-engine-uproperties.md) are used to provide visibility of the component in the Blueprint Editor.
2. Navigate to your `ExampleCharacter.cpp` file. Add the following libraries to the include line. ```cpp #include "GameFramework/SpringArmComponent.h" #include "Camera/CameraComponent.h" ```
3. Next, implement the following in the `AExampleCharacter` constructor. ```cpp AExampleCharacter::AExampleCharacter() { //Initialize the Camera Boom CameraBoom = CreateDefaultSubobject<USpringArmComponent>(TEXT("CameraBoom")); //Setup Camera Boom attachment to the Root component of the class CameraBoom->SetupAttachment(RootComponent); //Set the boolean to use the PawnControlRotation to true. CameraBoom->bUsePawnControlRotation = true; ``` <!-- truncated: 10 of 17 lines --> — see [source](setting-up-user-inputs-in-unreal-engine.md) > [!NOTE] > The component calls the [FObjectInitializer::CreateDefaultSubobject](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/CoreUObject/UObject/FObjectInitializer/CreateDefaultSubobject?application_version=5.5)template, then uses the [SetupAttachment](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/Components/USceneComponent/SetupAttachment?application_version=5.5) method to attach to a parent Scene Component. When setting the Camera Boom to use the Pawn's [control rotation](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/GameFramework/USpringArmComponent/bUsePawnControlRotation?application_version=5.5), it uses its parent pawn's rotation instead of its own.
4. Compile your code.

### Blueprint

###### Setting the Character Mesh

1. In the **Components** panel, select the **Mesh** Skeletal Mesh Component. ![components-mesh-select](https://dev.epicgames.com/community/api/documentation/image/c6be6aa6-a35b-4628-8648-e9bc6bd20cf0)
2. Navigate to **Details** > **Mesh** > **Skeletal Mesh** and expand the drop-down menu. Select **Browse Asset Options** > **Content** > **Show Engine Content**. ![show-engine-content](https://dev.epicgames.com/community/api/documentation/image/87807a22-0f98-4472-91d3-3a200b71d014)
3. Search for and select the **TutorialTPP** Skeletal Mesh. ![details-skeletalmesh-select](https://dev.epicgames.com/community/api/documentation/image/fd9c0bc2-74a5-49ac-96f9-b73149fe335f)
4. Navigate to the **Transform** category, then set the **Location** and **Rotation** vector values to (**0.0, 0.0, -90**) ![transform-details](https://dev.epicgames.com/community/api/documentation/image/6331d8e0-3f27-4120-9e90-45709e9dad91)
5. **Compile** and **Save**. ![compile-and-save](https://dev.epicgames.com/community/api/documentation/image/862de5f4-155a-4ee9-a3f4-0cc9c5e3357e)

### C++

###### Creating the Action/Axis Functions to your Input Component

1. In your `ExampleCharacter.h` class defaults, declare the following Input functions. ```cpp protected: void MoveForward(float AxisValue); void MoveRight(float AxisValue); ```
2. Navigate to your `ExampleCharacter.cpp` and implement your `MoveForward` and `MoveRight` methods. ```cpp void AExampleCharacter::MoveForward(float AxisValue) { if ((Controller != NULL) && (AxisValue != 0.0f)) { // find out which direction is forward const FRotator Rotation = Controller->GetControlRotation(); const FRotator YawRotation(0, Rotation.Yaw, 0); // get forward vector const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X); ``` <!-- truncated: 10 of 30 lines --> — see [source](setting-up-user-inputs-in-unreal-engine.md)
3. Navigate to the SetupPlayerInputComponent(UInputComponent\* PlayerInputComponent) method, then implement the following code. ```cpp void AExampleCharacter::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent) { Super::SetupPlayerInputComponent(PlayerInputComponent); PlayerInputComponent->BindAction("Jump", IE_Pressed, this, &ACharacter::Jump); PlayerInputComponent->BindAction("Jump", IE_Released, this, &ACharacter::StopJumping); PlayerInputComponent->BindAxis("MoveForward", this, &AExampleCharacter::MoveForward); PlayerInputComponent->BindAxis("MoveRight", this, &AExampleCharacter::MoveRight); PlayerInputComponent->BindAxis("Turn", this, &APawn::AddControllerYawInput); ``` <!-- truncated: 10 of 12 lines --> — see [source](setting-up-user-inputs-in-unreal-engine.md) > [!NOTE] > The [Player Input Component](input-overview-in-unreal-engine.md) links the AxisMappings and ActionMappings in your project to game actions. Both the Pawn and Character class contain methods that are inherited and can be used or extended for your custom characters. > In our example, we've used the Pawn's AddControllerYawInput and AddControllerPitchInput functions, and the Character's Jump and StopJumping functions.
4. Compile your code.

### Blueprint

###### Creating the Action/Axis Functions to your Input Events

1. Navigate to **My Blueprint** > **Functions**, click **Add**(**+**) to add two new functions. **MoveForward** and **MoveRight**. ![move-function](https://dev.epicgames.com/community/api/documentation/image/b867f122-24b3-4076-8aab-0aa5cf40bc7e)
2. Select the **MoveForward** function, navigate to the **Details** > **Inputs**, then click **Add**(**+**) to add a new **float** value input named **AxisValue**. ![image alt text](https://dev.epicgames.com/community/api/documentation/image/f9bb2ea2-5c27-4964-aa25-1ed23caba86a)
3. Copy or Implement the logic below for the **MoveForward** function. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_FunctionEntry Name="K2Node_FunctionEntry_0" ExtraFlags=201457664 FunctionReference=(MemberName="MoveForward") bIsEditable=True NodePosX=-32 NodePosY=16 NodeGuid=A0FF87524A53EDAA6CBEC48FEE0D9464 CustomProperties Pin (PinId=B427E05D444F66A59DA68E9A5D09AB7B,PinName="then",Direction="EGPD_Output",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallFunction_7346 B27FCDDF43B9261BD870CE965B82DF38,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=F01767A145595ED17A3E438A7F7BEFA2,PinName="AxisValue",Direction="EGPD_Output",PinType.PinCategory="real",PinType.PinSubCategory="double",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallFunction_7346 D95413A34BE985375A5C2F905CD8109F,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties UserDefinedPin (PinName="AxisValue",PinType=(PinCategory="real",PinSubCategory="double"),DesiredPinDirection=EGPD_Output) ``` <!-- truncated: 10 of 17 lines --> — see [source](setting-up-user-inputs-in-unreal-engine.md)
4. Select the **MoveRight** function, and add a new **float** value as instructed in step 2. ![image alt text](https://dev.epicgames.com/community/api/documentation/image/264c95b2-dfa3-48b5-a00a-3ec2aa822236)
5. Copy or Implement the logic below for the **MoveRight** function. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_FunctionEntry Name="K2Node_FunctionEntry_0" ExtraFlags=201457664 FunctionReference=(MemberName="MoveRight") bIsEditable=True NodePosX=64 NodePosY=-48 NodeGuid=5846746C4FEEF77A895638939B0C845C CustomProperties Pin (PinId=09949021438E59AA6E23A8B112C93B0D,PinName="then",Direction="EGPD_Output",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallFunction_7346 B27FCDDF43B9261BD870CE965B82DF38,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=0FE0FC0344DE295574151E8BA52B9628,PinName="AxisValue",Direction="EGPD_Output",PinType.PinCategory="real",PinType.PinSubCategory="double",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallFunction_7346 D95413A34BE985375A5C2F905CD8109F,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties UserDefinedPin (PinName="AxisValue",PinType=(PinCategory="real",PinSubCategory="double"),DesiredPinDirection=EGPD_Output) ``` <!-- truncated: 10 of 18 lines --> — see [source](setting-up-user-inputs-in-unreal-engine.md)
6. Navigate to the **Event Graph**. You need to set up your Axis and Action input events to call their respective functions. Copy or implement the logic below. **context_graph** _Blueprint graph snippet:_ ```text Begin Object Class=/Script/BlueprintGraph.K2Node_CallFunction Name="K2Node_CallFunction_0" FunctionReference=(MemberName="MoveForward",MemberGuid=C0341673464A891BBAB256A597CC129B,bSelfContext=True) NodePosX=752 NodePosY=96 NodeGuid=F58C25A840CC8F0AFBDAF29C9156738F CustomProperties Pin (PinId=0AB1925F4322FE3D3E6EB4A491889FC9,PinName="execute",PinToolTip="\nExec",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_InputAxisEvent_0 C6162D6E4C41B2636D72DB955E9701A2,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=75B681B34A8D4B3145A6B88572E666E2,PinName="then",PinToolTip="\nExec",Direction="EGPD_Output",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,) CustomProperties Pin (PinId=A75F913B4741D285583415B3E8CFF56F,PinName="self",PinFriendlyName=NSLOCTEXT("K2Node", "Target", "Target"),PinToolTip="Target\nSelf Object Reference",PinType.PinCategory="object",PinType.PinSubCategory="self",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUOb ```

### C++

#### Finished Code

###### ExampleCharacter.h

```cpp
#pragma once

		#include "CoreMinimal.h"
		#include "GameFramework/Character.h"
		#include "ExampleCharacter.generated.h"

		UCLASS()
		class SETTINGUPINPUT_API AExampleCharacter : public ACharacter
		{
			GENERATED_BODY()
```

<!-- truncated: 10 of 37 lines --> — see [source](setting-up-user-inputs-in-unreal-engine.md)

###### ExampleCharacter.cpp

```cpp
// Sets default values
		AExampleCharacter::AExampleCharacter()
		{
			//Initialize the Camera Boom
			CameraBoom = CreateDefaultSubobject<USpringArmComponent>(TEXT("CameraBoom"));

			//Setup its attachment to the Root component of the class
			CameraBoom->SetupAttachment(RootComponent);

			//Set the boolean to use the PawnControlRotation to true.
```

<!-- truncated: 10 of 76 lines --> — see [source](setting-up-user-inputs-in-unreal-engine.md)

#### Creating the Character Blueprint

1. Navigate to your **C++ Classes Folder** and right click your **ExampleCharacter**, from the drop down menu select **Create Blueprint class based on ExampleCharacter**. Name your Blueprint **BP\_ExampleCharacter**. ![Image](https://dev.epicgames.com/community/api/documentation/image/680f2cea-e066-4e17-ae6e-9458ce19802b)
2. In the **Components** panel, select the **Mesh** Skeletal Mesh Component. ![components-mesh-select](https://dev.epicgames.com/community/api/documentation/image/d037f9e0-e8b8-4ebb-b8bd-584d54ebec8a)
3. Navigate to **Details** > **Mesh** > **Skeletal Mesh** and expand the drop-down menu. In the Browser section, click the **Settings** Icon. Then from the context menu, select **Content** > **Show Engine Content**. ![show-engine-content](https://dev.epicgames.com/community/api/documentation/image/ddbb30c9-a1dd-4366-84ac-0dc4ca0adcb8)
4. Search for and select the **TutorialTPP** Skeletal Mesh. ![details-skeletalmesh-select](https://dev.epicgames.com/community/api/documentation/image/982297b0-962d-43f4-9f38-2f548184e2e2)
5. Navigate to the **Transform** category, then set the **Location** and **Rotation** vector values to (**0.0, 0.0, -90**) ![transform-details](https://dev.epicgames.com/community/api/documentation/image/9b3fbeb7-279c-44bb-968b-6bbadfccf061)

### Blueprint

#### Finished Blueprint

###### MoveForward

![move-function](https://dev.epicgames.com/community/api/documentation/image/0c0bb9ea-cfe1-4b46-98db-bdc4822bfa47)

###### MoveRight

![move-right](https://dev.epicgames.com/community/api/documentation/image/85d9f0bc-ba65-4118-b73f-2d90e37a41f3)

###### Event Graph

![event-graph](https://dev.epicgames.com/community/api/documentation/image/f11ee407-dffe-46d7-9194-6964e909c500)

## Creating the GameMode Blueprint

### Blueprint

The [GameMode](game-mode-and-game-state-in-unreal-engine.md) defines the game's set of rules. These rules include what default pawn the player will spawn as when the game is launched. You need to set up these rules to spawn the Player Character you created.

1. In the **Content Drawer**, click **Add(+)** to create a new **Blueprint Class**, then from the drop down menu choose **Game Mode Base** as your **Parent Class**. Name your game mode "**BP\_InputGameMode**". ![image alt text](https://dev.epicgames.com/community/api/documentation/image/ceafe88b-a9dc-4077-bcbb-afb7daae5205)
2. In the **Class** defaults, navigate to **Classes** > **Default Pawn Class**, and select **BP\_ExampleCharacter**. ![image alt text](https://dev.epicgames.com/community/api/documentation/image/331a6c43-bab7-4d91-a9e2-3557790a1192)
3. **Compile** and **Save**. ![compile-and-save](https://dev.epicgames.com/community/api/documentation/image/19b0c468-a08a-4e8d-8980-7d71101af48c)
4. Navigate to **Edit** > **Project Settings** > **Maps and Modes**. Set the **Default GameMode** to **BP\_InputGameMode**. ![image alt text](https://dev.epicgames.com/community/api/documentation/image/bc924800-0696-4a4c-b231-db2c76b9712f)
5. Navigate to the **Editor** and select **Play** (**Play in Editor**) ![play-in-editor](https://dev.epicgames.com/community/api/documentation/image/d9eb6ec6-9ce1-440b-b7af-d71eddde00ed)

You can now control your character's movement using the W, A, S, D keys. Moving the mouse moves the camera, and pressing the spacebar causes the character to jump.

### C++

The [GameMode](game-mode-and-game-state-in-unreal-engine.md) defines the game's set of rules. These rules include what default pawn the player will spawn when the game is launched. You need to set up these rules to spawn the Player Character you created.

1. In the **Content Drawer**, navigate to your **C++ Classes** folder, right-click the **SettingUpInputGameModeBase**, then in the drop-down menu select **Create Blueprint Based on SettingUpInputGameModeBase**. Name your game mode Blueprint "**BP\_InputGameMode**". ![image alt text](https://dev.epicgames.com/community/api/documentation/image/f0aafd85-1990-43f1-8fec-4f8c8d79620d)
2. In the **Class** defaults, navigate to **Classes** > **Default Pawn Class**, and select the **BP\_ExampleCharacter**. ![image alt text](https://dev.epicgames.com/community/api/documentation/image/bde9f279-d26f-4867-ae4b-2e10463f0a67)
3. **Compile** and **Save**. ![compile-and-save](https://dev.epicgames.com/community/api/documentation/image/aca49ed0-1e48-4ff4-b6dc-b2f599adaa23)
4. Navigate to **Edit** > **Project Settings** > **Maps and Modes**. Set the **Default GameMode** to **BP\_InputGameMode.** ![project-settings](https://dev.epicgames.com/community/api/documentation/image/e82a3220-df1b-458f-b47e-cc6560d0c34e)
5. Navigate to the **Editor** and select **Play** (**Play in Editor**) ![play-in-editor](https://dev.epicgames.com/community/api/documentation/image/03403fa6-4cae-4883-b161-8a90ac3b5865)

You can now control your character's movement using the W, A, S, D keys. Moving the mouse moves the camera, and pressing the spacebar causes the character to jump.

## Result

![image alt text](https://dev.epicgames.com/community/api/documentation/image/3d644240-c7ba-46eb-b334-3aa0ddf9ec39)
