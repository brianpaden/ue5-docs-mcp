# Using the OnHit Event

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-the-onhit-event

> Application Version: 5.8

A tutorial to for using the OnHit Event in Unreal Engine.

Imagine you are creating a game that involves any kind of damage to a player, enemy, or object. In that case, chances are you will encounter a situation where you need to determine if those objects were hit by something and if so, what hit them, where the impact point was, or other information regarding the hit detected.
The **OnHit Event** provides this information when the collision occurs, then you can use the data to drive changes in your game. Whether it affects health, destroys an object, or causes other gameplay-related actions.

In this tutorial, you will use the **OnComponentHit** and **Function** [Events](events-in-unreal-engine.md) to apply damage to an Actor that will be represented by changing the Actor's mesh material. The Events will also apply an impulse at the hit location to push the Actor, simulating the effects of being hit by a projectile and applying force at the hit location.

### Blueprint

#### Project Setup

1. Begin by creating a new **Games** > **First Person** > **Blueprint** Project named **OnHit**.

![Image](https://dev.epicgames.com/community/api/documentation/image/0a95fb99-0d91-423b-b563-c62545e28006)

#### Creating the Mesh Material

1. Navigate to the **Content Browser**, and find the **LevelPrototyping/Materials** folder.
2. Select **MI\_SolidBlue**, then duplicate (**CTRL+ D**) and rename the newly duplicated asset **MI\_Solid\_Red**. ![Image](https://dev.epicgames.com/community/api/documentation/image/dd18b887-d748-4edd-a334-afcc9d109653)
3. Double-click to open the asset, then select and edit the **Base Color** to the color red. ![Image](https://dev.epicgames.com/community/api/documentation/image/6b405e3e-f324-49dc-b161-e3e1153497ff)
4. **Save** the asset.

#### Creating the Cube Actor

1. Navigate to the **Content Browser**, and find the **LevelPrototyping/Meshes** folder.
2. **Right-click** on **SM\_ChamferCube** Static Mesh and select **Asset Actions >** **Create Blueprint Using This..**. ![Image](https://dev.epicgames.com/community/api/documentation/image/04c126c0-9bc1-45be-be12-1b8bf8ee8b62)
3. Name your Blueprint **BP\_Cube**. > [!NOTE] > Be sure to choose a folder save location for the new Blueprint.
4. In the **Details** panel, set **Physics** > **Simulate Physics** to **True**. ![Image](https://dev.epicgames.com/community/api/documentation/image/fbd267f4-e4b0-41d9-a50e-55867e5426fe)
5. In the **Details** panel, click **Events** > **On Component Hit**. ![Image](https://dev.epicgames.com/community/api/documentation/image/c718aab5-3c0a-4083-ac65-2be2470a1afb)
6. This adds a new node to and opens the **Event Graph**. ![Image](https://dev.epicgames.com/community/api/documentation/image/acd89ca4-467b-43c5-bc60-6ddab30ba409)
7. **Left-click** and drag off of the **Other Actor** pin, then search for and add the **Cast To FirstPersonProjectile** node. ![Here you are casting to another Blueprint called the FirstPersonProjectile Blueprint and making sure that when you hit the BP_Cube, it is the FirstPersonProjectile Blueprint that hits it. If it is, you can apply an additional script to change the mesh's material, signifying that it has taken damage. If it isn't, you won't do anything.](https://dev.epicgames.com/community/api/documentation/image/7a343b26-7090-42b4-92ed-21575342e0d2)
8. Drag off the **Hit** pin and add a **Break Hit Result** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/7d5a8f3c-8bfc-431b-bd41-cfcc7b11c1d2)
9. Drag off the **Hit Actor** pin from the **Break Hit Result** and add the **Apply Point Damage** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/8c2095ef-ff90-43b9-a40d-aacd9ce9c4bf)
10. On the **Apply Point Damage** node, set the **Base Damage** to **100** and set the **Damage Type Class** to **Damage Type**. ![The Apply Point Damage node specifies the amount of damage, and the location where the damage is inflicted.](https://dev.epicgames.com/community/api/documentation/image/b838f07a-e214-4038-86d5-89ecf31efd67)
11. On the **Apply Point Damage** node, connect the remaining wires. Connect the **As BP First Person Projectile** pin to the **Damage Causer** pin. Connect the **Impact point** to the **Hit from Direction** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/c7ca66be-7cd6-4d07-b80e-9050601b1c62)
12. **Compile** and **Save**.

##### Implementing the Damage functionality

Now that you created functionality to inflict damage on a cube when a projectile collides with it, you need to implement a function that sets the cube mesh's material when it receives damage, then after a delay resets the mesh back to its original material.

1. Navigate to **My Blueprint** > **Functions** and click **Add** (**+**) to create a new function named **OnTakeDamage**. ![Image](https://dev.epicgames.com/community/api/documentation/image/6fdcab51-1fe0-4104-985e-f6164215fc00)
2. From the **Components** tab, Click and drag the **StaticMesh Component** onto the event graph. ![Image](https://dev.epicgames.com/community/api/documentation/image/62031831-4b20-41e6-b7b2-ec9ff6d92c15)
3. Click and drag off of the Static Mesh pin and from the actions menu select **Set Material**, then change the **Material** parameter to the **MI\_Solid\_Red** material asset that you created earlier. ![Image](https://dev.epicgames.com/community/api/documentation/image/184f43b1-d6d9-4f5a-87f1-c4b23f97f99e)
4. **Compile** and **Save**.
5. Navigate to **My Blueprint** > **Functions** and click **Add**(**+**) to create a new function named **Damage Reset**. ![Image](https://dev.epicgames.com/community/api/documentation/image/2b06429a-9fd1-41d8-803e-6fed62bed9f1)
6. From the **Components** tab, click and drag the **StaticMesh Component** onto the event graph.
7. Click and drag off of the **Static Mesh** pin and from the actions menu select **Set Material**, then change the **Material** parameter to the **MI\_Solid\_Blue** material asset. ![Image](https://dev.epicgames.com/community/api/documentation/image/3e7de425-7fdc-4173-b0f8-501575037aa7)
8. Click and drag off the execution pin of the **Apply Point Damage** node, then search for and select the **On Take Damage** function. ![Image](https://dev.epicgames.com/community/api/documentation/image/aecfef38-0023-42b8-a4b5-56970a87127c)
9. Click and drag off the execution pin of the **On Take Damage** function, then search for and select **Delay**. ![Image](https://dev.epicgames.com/community/api/documentation/image/136d4ba9-1dde-405e-b0ba-ed30fb3264bc)
10. Click and drag off the **Completed** execution pin from the **Delay** node, then search for and select **Damage Reset**. ![Image](https://dev.epicgames.com/community/api/documentation/image/fb684344-cd97-4ab4-972d-4daf66af58fa)
11. **Compile** and **Save**.

##### Finished Blueprint

![Image](https://dev.epicgames.com/community/api/documentation/image/4acc5700-74f9-4b82-b541-7bc1742df174)

#### Setting up the Level

1. Drag the **BP\_Cube** into the level from the **Content Browser**. ![Image](https://dev.epicgames.com/community/api/documentation/image/1585ad66-50a9-4d95-94c9-52495eb4d1c5)
2. Navigate to the **Outliner** > **Simulated Cubes**, select all **SM\_ChauferCubes** then right-click and select **Replace Selected Actors with** > **BP\_Cube**. ![Image](https://dev.epicgames.com/community/api/documentation/image/cd1d6cf6-4a92-4b8e-920b-476b2aef7d0a)
3. Click **Play** to play in the editor and use the left-mouse button to fire a projectile at the cube. ![Image](https://dev.epicgames.com/community/api/documentation/image/4e60d066-6bea-4bcc-9b4a-afd73693c0f3)
4. When you play in the editor, you will see that when you hit the cube with the projectile you fire It causes the cube to take damage and change its mesh material, and applies an impulse at the location where the cube was hit causing it to move opposite the direction of the projectile. The amount of force applied is defined inside the **FirstPersonProjectile** Blueprint which uses the **Event Hit** node to determine when the projectile actually hits something.
5. In the **Content/FirstPersonBP/Blueprints** folder, open the **FirstPersonProjectile** Blueprint. ![Image](https://dev.epicgames.com/community/api/documentation/image/405f7057-b949-4bc2-be73-35a30a4a0808)

The script in this Blueprint checks to see if the object hit is simulating physics (which you set to true on your cube Blueprint). If it is, it then applies an Impulse at the location it hits (the amount is defined inside the green box). You can adjust this value to increase or decrease the amount of impulse applied when a hit occurs.

### C++

#### Project Setup

1. Begin by creating a new **Games** > **First Person** > **C++** Project named **OnHit**. ![Image](https://dev.epicgames.com/community/api/documentation/image/7c805698-097e-4788-90d6-76379192efb3)

#### Creating the Mesh Material

1. Navigate to the **Content Browser**, and find the **LevelPrototyping/Materials** folder.
2. Select **MI\_SolidBlue**, then duplicate (**CTRL+ D**) and rename the newly duplicated asset **MI\_Solid\_Red**. ![Image](https://dev.epicgames.com/community/api/documentation/image/6108d51a-563f-42f3-a250-5f7127e9251d)
3. Double-click to open the asset, then select and edit the **Base Color** to the color red. ![Image](https://dev.epicgames.com/community/api/documentation/image/bdbc8637-a17e-47cd-8d76-2a7e194aadf7)
4. **Save** the Asset.

#### Creating the Cube Actor

1. In the **Editor**, click **Add(+)** > **New C++ Class**, then choose **Actor** as your parent class and name your class **Cube**. ![Image](https://dev.epicgames.com/community/api/documentation/image/f13ec163-adbc-4059-878d-a9b31c62643e)
2. Declare the following class defaults in your `cube.h` file ```cpp UPROPERTY(EditDefaultsOnly, BlueprintReadWrite) class UStaticMeshComponent* CubeMesh; UPROPERTY(EditDefaultsOnly, BlueprintReadWrite) UMaterialInstance* CubeMaterial; UPROPERTY(EditDefaultsOnly, BlueprintReadWrite) UMaterialInstance* DamagedCubeMaterial; FTimerHandle DamageTimer; ``` <!-- truncated: 10 of 14 lines --> — see [source](using-the-onhit-event.md)
3. Next, in your `cube.cpp` file, declare the following class libraries. ```cpp #include "Kismet/GameplayStatics.h" #include "OnHitProjectile.h" ```
4. Navigate to the cube constructor and implement the following functionality. ```cpp ACube::ACube() { CubeMesh = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("CubeMesh")); DamagedCubeMaterial = CreateDefaultSubobject<UMaterialInstance>(TEXT("DamageMaterial")); CubeMaterial = CreateDefaultSubobject<UMaterialInstance>(TEXT("CubeMaterial")); CubeMesh->SetSimulatePhysics(true); } ```

##### Implementing the Damage functionality

Now that you created a cube, you need to implement a function that sets the mesh's material when it receives damage, then after a delay resets the mesh back to its original material.

1. Declare the following code in your `cube.h` file. ```cpp void OnTakeDamage(); void ResetDamage(); ```
2. Navigate to the `cube.cpp` file and implement the following for the `ACube::BeginPlay` function. ```cpp void ACube::BeginPlay() { CubeMesh->OnComponentHit.AddDynamic(this, &ACube::OnComponentHit); } ```
3. Implement the `ACube::OnTakeDamage` function. ```cpp void ACube::OnTakeDamage() { CubeMesh->SetMaterial(0, DamagedCubeMaterial); GetWorld()->GetTimerManager().SetTimer(DamageTimer, this, &ACube::ResetDamage, 1.5f, false); } ```
4. Next, implement the `ACube::ResetDamage` function. ```cpp void ACube::ResetDamage() { CubeMesh->SetMaterial(0,CubeMaterial); } ```
5. Finally, navigate to the `ACube::OnComponentHit` function and implement the following code. ```cpp void ACube::OnComponentHit(UPrimitiveComponent* HitComp, AActor* OtherActor, UPrimitiveComponent* OtherComp, FVector NormalImpulse, const FHitResult& Hit) { if (AOnHitProjectile* HitActor = Cast<AOnHitProjectile>(OtherActor)) { UGameplayStatics::ApplyDamage(this, 20.0f, nullptr, OtherActor, UDamageType::StaticClass()); OnTakeDamage(); } } ```
6. Compile your code.
7. In the editor, navigate to **C++ Classes** > **Cube** then right-click on the **Cube Actor** and select **Create Blueprint class based on Cube**. ![Image](https://dev.epicgames.com/community/api/documentation/image/f0fc33e0-0e5e-44b0-b741-89ca6e3c5967)
8. From the Components tab, select the **Cube Mesh**, then navigate to **Details** > **Static Mesh** and select the **SM\_ChamferCube** asset. ![Image](https://dev.epicgames.com/community/api/documentation/image/2b2431eb-7189-4b0a-aede-d368a95e6bd0)
9. In the class defaults of the **BP\_Cube**, set the **Cube Material** to the **MI\_Solid\_Blue** asset, and the **Damaged Cube Material** to the **MI\_Solid\_Red** asset. ![Image](https://dev.epicgames.com/community/api/documentation/image/4fe8516e-6f76-4da7-ad1a-a9fc51cf804b)
10. **Compile** and **Save**.

##### CubeActor.h

```cpp
#pragma once

		#include "CoreMinimal.h"
		#include "GameFramework/Actor.h"
		#include "Cube.generated.h"

		UCLASS()
		class ONHIT_API ACube : public AActor
		{
			GENERATED_BODY()
```

<!-- truncated: 10 of 42 lines --> — see [source](using-the-onhit-event.md)

##### CubeActor.cpp

```cpp
#include "Cube.h"
		#include "Kismet/GameplayStatics.h"
		#include "OnHitProjectile.h"

		// Sets default values
		ACube::ACube()
		{
			// Set this actor to call Tick() every frame.  You can turn this off to improve performance if you don't need it.
			PrimaryActorTick.bCanEverTick = true;
```

<!-- truncated: 9 of 52 lines --> — see [source](using-the-onhit-event.md)

#### Setting up the Level

1. Drag the **BP\_Cube** into the level from the **Content Browser**. ![Image](https://dev.epicgames.com/community/api/documentation/image/2b7197ef-8b44-4537-a03f-6a18a18bd3a1)
2. Navigate to the **Outliner** > **Simulated Cubes**, select all **SM\_ChauferCubes** then right-click and select **Replace Selected Actors with** > **BP\_Cube**. ![Image](https://dev.epicgames.com/community/api/documentation/image/386f981d-6b3b-43f8-b8a3-fab1539cfed1)
3. Click **Play** to play in the editor and use the left-mouse button to fire a projectile at the cube.
4. When you play in the editor, you will see that when you hit the cube with the projectile fired it causes the cube to take damage and change its mesh material, and applies an impulse at the location where it was hit causing it to move opposite the direction of the projectile. ![Image](https://dev.epicgames.com/community/api/documentation/image/8bb51b60-081a-4245-a5bd-dfb1ab1a325c)
5. The amount of force applied is defined inside the `OnHitProjectile.cpp` file which uses the **OnHit** function to determine when the projectile actually hits something. ```cpp void AOnHitCPPProjectile::OnHit(UPrimitiveComponent* HitComp, AActor* OtherActor, UPrimitiveComponent* OtherComp, FVector NormalImpulse, const FHitResult& Hit) { // Only add impulse and destroy projectile if we hit a physics if ((OtherActor != nullptr) && (OtherActor != this) && (OtherComp != nullptr) && OtherComp->IsSimulatingPhysics()) { OtherComp->AddImpulseAtLocation(GetVelocity() * 100.0f, GetActorLocation()); Destroy(); } ``` <!-- truncated: 10 of 12 lines --> — see [source](using-the-onhit-event.md)
