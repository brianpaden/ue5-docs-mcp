# Remote Procedure Calls

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/remote-procedure-calls-in-unreal-engine

> Application Version: 5.8

Call functions on remote machines across a network.

**Remote Procedure Calls (RPCs)** are functions called locally that execute remotely on one or more connected machines. RPCs help clients and the server call functions on one another over a network connection. RPCs are unidirectional function calls, as such, they cannot specify a return value. The primary use case for RPCs is to perform unreliable gameplay events that are transient or cosmetic in nature. These could include events such as:

- Playing sounds
- Spawning particles
- Performing Animations

RPCs are an important mechanism that supplement replicated properties that use the `Replicated` or `ReplicatedUsing` specifiers. To call an RPC, you must call the RPC from an actor or actor component and set the actor and relevant actor component to replicate.

It is important to first understand how ownership works with RPCs, since actor ownership determines where RPCs remotely execute. For more information about actor ownership, see the [Actor Owner and Owning Connection](actor-owner-and-owning-connection-in-unreal-engine.md) documentation.

## Types of RPC

There are four different types of RPCs as outlined in the following table:

| Metadata Specifier | Description |
| --- | --- |
| `Client` | The RPC is executed on the owning client connection for this actor. |
| `Server` | The RPC is executed on the server. > [!NOTE] > Must be called from the client that owns this actor. |
| `Remote` | The RPC is executed on the remote side of the connection. > [!NOTE] > The remote side of the connection can be either the server or the client, but the RPC must be called on an actor that is owned by a client. The RPC behaves like both a `Client` and a `Server` RPC, but is never executed on the local side of the connection, only the remote side. |
| `NetMulticast` | The RPC is executed on the server and all currently connected clients the actor is relevant for. > [!NOTE] > `NetMulticast` RPCs are designed to be called from the server, but can be called from clients. A `NetMulticast` RPC called from a client only executes locally. |

## Structure of an RPC

All RPCs consist of two pieces:

- The base function defined in your header file. **DerivedActor.h** ```cpp UFUNCTION(Client) void ClientRPC(); ```
- The implementation function that contains the base function implementation in your source file. **DerivedActor.cpp** ```cpp #include "DerivedActor.h" void ClientRPC_Implementation() { } ```

Unreal Engine's reflection and replication systems manage the lower level details, but require that you define and implement these pieces. The following sections explain how to declare and implement an RPC.

## Create an RPC

To create an RPC for an actor, follow these steps:

1. Choose one of the function metadata specifiers from the [Types of RPC](remote-procedure-calls-in-unreal-engine.md) section: **DerivedActor.h** ```cpp #pragma once #include "DerivedActor.generated.h" UCLASS() class ADerivedActor : public AActor { GENERATED_BODY() public: ``` <!-- truncated: 10 of 23 lines --> — see [source](remote-procedure-calls-in-unreal-engine.md) > [!TIP] > It is a convention to prepend the names of RPC functions with the type of RPC: > *`Client` for Client RPC functions.* `Server` for Server RPC functions. > \* `Multicast` for Network Multicast RPC functions. > > This is useful to determine at a glance what machines this function call is intended for during a multiplayer session.
2. Ensure that your `AActor`-derived class is set to replicate within the derived actor's constructor: **DerivedActor.cpp** ```cpp ADerivedActor::ADerivedActor(const class FPostConstructInitializeProperties & PCIP) : Super(PCIP) { bReplicates = true; } ```
3. Implement your RPC’s `_Implementation` function: **DerivedActor.cpp** ```cpp #include "DerivedActor.h" void ADerivedActor::ClientRPC_Implementation() { // This log will print on every machine that executes this function. UE_LOG(LogTemp, Log, TEXT("ClientRPC executed.")) } void ADerivedActor::ServerRPC_Implementation() { ``` <!-- truncated: 10 of 20 lines --> — see [source](remote-procedure-calls-in-unreal-engine.md)

## Execute an RPC

To execute an RPC, call the standard version of the RPC function:

```cpp
// Call from client to run on server
	ADerivedClientActor* MyDerivedClientActor;
	MyDerivedClientActor->ServerRPC();

	// Call from server to run on client
	ADerivedServerActor* MyDerivedServerActor;
	MyDerivedServerActor->ClientRPC();

	// Call from server to run on server and all relevant clients
	ADerviedServerActor* MyDerivedServerActor;
```

<!-- truncated: 10 of 11 lines --> — see [source](remote-procedure-calls-in-unreal-engine.md)

## Unicast Versus Multicast

`Client`, `Server`, and `Remote` RPCs are unicast RPCs. *Unicast* RPCs are so named because they execute on a single machine. `NetMulticast` is a *multicast* RPC because it executes on multiple machines.

## Matrix of RPC Execution

The following table describes on which machine an RPC is executed depending on what type of RPC it is, what machine it is called from, and the owning connection for the actor calling the RPC. You can read the columns of the following tables as follows:

A [*Type of RPC*] called from a/the [*Calling Machine*] whose associated actor's owning connection is a/the [*Owning Connection*] is executed on the [*Executing Machine*].

For example, the first row in the Server RPC table reads:

- A *Server RPC* called from the *Server* whose associated actor's owning connection is the *Client* is executed on the *Server*.

The last row in the Client RPC table reads:

- A *Client RPC* called from the *Client* whose associated actor's owning connection is *None* is executed on the *Invoking Client*.

### Server RPC

| Calling Machine | Owning Connection | Executing Machine |
| --- | --- | --- |
| Server | Client | Server |
| Server | Server | Server |
| Server | None | Server |
| Client | Invoking Client | Server |
| Client | Different Client | Dropped |
| Client | Server | Dropped |
| Client | None | Dropped |

### Client RPC

| Calling Machine | Owning Connection | Executing Machine |
| --- | --- | --- |
| Server | Owning Client | Owning Client |
| Server | Server | Server |
| Server | None | Server |
| Client | Invoking Client | Invoking Client |
| Client | Different Client | Invoking Client |
| Client | Server | Invoking Client |
| Client | None | Invoking Client |

### Remote RPC

| Calling Machine | Owning Connection | Executing Machine |
| --- | --- | --- |
| Server | Owning Client | Owning Client |
| Server | Server | Dropped |
| Server | None | Dropped |
| Client | Invoking Client | Server |
| Client | Different Client | Dropped |
| Client | Server | Dropped |
| Client | None | Dropped |

### Net Multicast RPC

| Calling Machine | Owning Connection | Executing Machine |
| --- | --- | --- |
| Server | Client | Server and all Clients the invoking actor is relevant for |
| Server | Server | Server and all Clients the invoking actor is relevant for |
| Server | None | Server and all Clients the invoking actor is relevant for |
| Client | Invoking Client | Invoking Client |
| Client | Different Client | Invoking Client |
| Client | Server | Invoking Client |
| Client | None | Invoking Client |

## Reliability

RPCs in Unreal Engine are marked as either reliable or unreliable:

| Metadata Specifier | Description | Order of Execution |
| --- | --- | --- |
| `Reliable` | This RPC is re-sent until it is acknowledged by the receiver. All subsequent RPC executions are suspended until this RPC is acknowledged. | Guaranteed in order. |
| `Unreliable` | This RPC is not executed if the packet is dropped. | No order guarantee. |

> [!NOTE]
> RPCs are unreliable by default. Reliable RPCs require additional bandwidth, as such, use them sparingly.

> [!TIP]
> For more information about order of execution guarantees for replication in Unreal Engine, see the [Replicated Object Execution Order](replicated-object-execution-order-in-unreal-engine.md) documentation.

### Specify RPC Reliability

To specify the reliability of an RPC, add the appropriate metadata specifier for your RPC:

**DerivedActor.h**

```cpp
#pragma once

	#include "DerivedActor.generated.h"

	UCLASS()
	class ADerivedActor : public AActor
	{
		GENERATED_BODY()

	public:	
```

<!-- truncated: 10 of 23 lines --> — see [source](remote-procedure-calls-in-unreal-engine.md)

## Send Policy

It is possible to assign RPCs an explicit send policy that affects the ordering of RPCs. This can be done by specifying an `ERemoteFunctionSendPolicy`:

| Value | Description |
| --- | --- |
| `Default` | The RPC is serialized in the [bunch](remote-procedure-calls-in-unreal-engine.md#bunch) immediately and the bunch is sent in the next net update at the end of the frame. |
| `ForceSend` | If the RPC is triggered in `NetDriver::PostTickDispatch`, the RPC is serialized in the bunch immediately and sent over the network. If the RPC is triggered during the rest of the tick, the RPC is sent according to the `Default` behavior. This is a special RPC optimization that works under the following conditions: Only supported by Replication Graph and Iris Works on RPCs called in `NetWorldTickTime` where incoming packets are processed and RPCs sent from remote connections are executed. > [!TIP] > This optimization reduces latency for important gameplay events by sending data at the beginning of the frame instead of at the end. This can reduce latency at the cost of more CPU usage and additional bandwidth. |
| `ForceQueue` | The RPC is serialized in the bunch at the end of the net update if there is any bandwidth left. |

To specify a send policy for RPCs in your project, see [UNetDriver::ProcessRemoteFunctionForChannel](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/Engine/UNetDriver/ProcessRemoteFunctionForChannel?application_version=5.5). For more information about guarantees with respect to the order of execution for RPCs on remote machines, see the [Replicated Object Execution Order](replicated-object-execution-order-in-unreal-engine.md) documentation.

##### Bunch

In Unreal Engine networking, a network packet is composed of several bunches. A *bunch* is a collection of property changes and RPCs for a particular replicated object, such as an actor.

## Server RPC Validation

Server RPC validation implements a *trust and verify* networking policy. The server trusts the information that the client communicates to it, but always verifies that this information follows the rules and constraints defined by the game on the server.

You can mark a server RPC with the `WithValidation` `UFUNCTION` metadata and define a corresponding server RPC validation function. The validation function has the same name as your RPC function, but with `_Validate` appended to the end of the function name. The return type is a boolean, and it takes the same parameters as the RPC function that it is associated with. The validation function helps the server determine whether an RPC should or should not run, depending on the validation logic you define. When a client makes a call to execute a server RPC, the validation function is called first on the server.

The following occurs based on the output of the validation function:

- If the inputs pass validation, the implementation is called.
- If the inputs fail validation, the invoking client is disconnected from the server.

### Add a Validation Implementation

To add a validation function for your RPC, follow these steps:

1. Follow the steps to [Declare a Server RPC](remote-procedure-calls-in-unreal-engine.md) and add the `WithValidation` metadata specifier: **DerivedActor.h** ```cpp #pragma once #include "DerivedActor.generated.h" UCLASS() class ADerivedActor : public AActor { GENERATED_BODY() public: ``` <!-- truncated: 10 of 19 lines --> — see [source](remote-procedure-calls-in-unreal-engine.md)
2. Implement the validation function: **DerivedActor.h** ```cpp #include "DerivedActor.h" // RPC Validation Implementation bool ServerUnreliableRPC_Validate(int32 RecoverHealth) { if (Health + RecoverHealth > MAXHEALTH) { return false; } return true; ``` <!-- truncated: 10 of 17 lines --> — see [source](remote-procedure-calls-in-unreal-engine.md)

> [!WARNING]
> If a server RPC fails validation, the calling client is disconnected.

## RPCs in Blueprint

The same types of RPCs, reliability options, and execution logic that exist for RPCs in C++ also exist for RPCs in Blueprint.

### Create a Blueprint RPC

You can also create RPCs in Blueprint using replicated Blueprint events. To create a replicated Blueprint event, follow these steps:

1. Create or open a Blueprint Actor or Actor-derived class.
2. Ensure that your Blueprint is set to **Replicate** in your Blueprint's **Details Panel**. ![Set actor to replicate.](https://dev.epicgames.com/community/api/documentation/image/b53b0018-4dab-45f5-81ed-b2c302a1e65c)
3. Open your Blueprint's **Event Graph**. ![Open Blueprint event graph.](https://dev.epicgames.com/community/api/documentation/image/93300fea-6bb0-4738-9d9a-8249264004ff)
4. Right-click and choose **Add Event > Add Custom Event…** ![Add a custom event.](https://dev.epicgames.com/community/api/documentation/image/d24ac34e-7675-4fde-b8db-d22014da2e77)
5. Click on your **CustomEvent** node to bring up the **Details Panel**. ![Open Custom Event details panel.](https://dev.epicgames.com/community/api/documentation/image/3fad3640-437f-4a4c-b301-6c7b85285fed)
6. You can choose whether your event replicates, which type of replication it uses, and whether it is reliable or unreliable under **Details Panel > Graph > Replicates**. ![Set Custom Event to replicate.](https://dev.epicgames.com/community/api/documentation/image/b71204c0-dcb7-43f9-a2fb-fddc702bf79a)
7. Once you have chosen your desired settings, define your RPC functionality in your Blueprint's Event Graph. ![Implement replicated event.](https://dev.epicgames.com/community/api/documentation/image/ffb707ce-f97f-4601-b3b5-6b080878f3df)

### Execute a Blueprint RPC

You can execute a Blueprint RPC like any other Blueprint event, but the same rules apply as for RPCs defined in C++. An RPC can only be executed from a replicated actor or actor component with a valid owner and owning connection.

> [!NOTE]
> `Remote` RPCs are not currently exposed to Blueprints.
