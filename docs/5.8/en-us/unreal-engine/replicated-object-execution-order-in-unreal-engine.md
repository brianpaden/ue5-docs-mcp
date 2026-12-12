# Replicated Object Execution Order

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/replicated-object-execution-order-in-unreal-engine

> Application Version: 5.8

Unreal Engine's (UE) network replication uses a combination of reliable and unreliable communication methods to transfer information between servers and connected clients. *Reliable* communication is continually sent, halting all other network communication, until the receiving machine acknowledges it. *Unreliable* communication is sent and not resent during the current network tick if the receiving machine does not acknowledge receipt.

It is essential to understand what is guaranteed when it comes to actor property and remote procedure call (RPC) replication with respect to the relative ordering of this communication and what you can do to take this into account in your game code. This page describes what guarantees UE's replication system makes and, equally as important, does not make.

## Actor Properties

Actor property updates are unreliable and sent in a single bunch. They can be thought of as a single, unreliable RPC sent after all other RPCs, but before queued RPCs. For more information about queued RPCs, see the [Force Queue](https://dev.epicgames.com/documentation/unreal-engine/replicated-object-execution-order-in-unreal-engine?application_version=5.5) section of this page.

### Replicated Using Order

There is no deterministic order between the OnRep (RepNotify) callbacks of different replicated variables. The call order on the client has no relation with a variable marked dirty or its declaration location in memory. If you need a reliable order between multiple variables, we recommend that you store them together in a struct.

If the order of an actor's property replication is important to your game, you might need to implement OnReps to track per-frame property updates. After the replicated values are received and their OnReps called, you can handle the changes in the [UObject::PostRepNotifies](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/CoreUObject/UObject/UObject/PostRepNotifies?application_version=5.5) function. You might also need to save certain received values in their respective OnReps until they are ready to be used.

## Remote Procedure Calls

The replication system in Unreal Engine executes RPCs as reliably as possible, so gameplay systems can be built without worrying about networking side effects.

### Order Across Actors

There is no mechanism in which the original call order of RPCs across multiple actors is preserved and reapplied on a remote machine. Consider the following example of RPC call order on the sending machine:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "AActor* MyActor;\n    AActor* OtherActor;\n\n    // Valid MyActor pointer\n    MyActor-&gt;ClientRPC1();\n    OtherActor-&gt;ClientRPC2();\n    MyActor-&gt;ClientRPC3();",
  "lines_of_code": 7,
  "id": 150616,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MTYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--a94e4034d590aca70bf2999e6c09808b59699d653f0f97172760339a644dfbc8",
  "settings": {
    "is_hidden": false
  }
}
```

In this example, the execution order of the RPCs on the receiving machine is *not* deterministic, and the RPCs can execute in any possible combination on the receiving machine:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "RPC1 --&gt; RPC2 --&gt; RPC3\n    RPC1 --&gt; RPC3 --&gt; RPC2\n    RPC2 --&gt; RPC1 --&gt; RPC3\n    RPC2 --&gt; RPC3 --&gt; RPC1\n    RPC3 --&gt; RPC1 --&gt; RPC2\n    RPC3 --&gt; RPC2 --&gt; RPC1",
  "lines_of_code": 6,
  "id": 150617,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MTcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--1c10a13237f9478532dd2a68ba91b505deeb167c16581c84ce8f53ccd0621a5f",
  "settings": {
    "is_hidden": false
  }
}
```

### Order Inside an Actor

The replication system does guarantee the call order of reliable RPCs on the same actor. The order in which they are executed on the receiving machine is the same order in which they are called on the sending machine. If the call order on the sending machine is:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "AActor* MyActor;\n\n    // Valid MyActor pointer\n    MyActor-&gt;ClientReliableRPC1();\n    MyActor-&gt;ClientReliableRPC2();\n    MyActor-&gt;ClientReliableRPC3();",
  "lines_of_code": 6,
  "id": 150618,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MTgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--a88f8421c871b6339443fbb5f79e9db4e5b5ee723e207a6423c9e56bdd40637c",
  "settings": {
    "is_hidden": false
  }
}
```

then the receiving machine always executes the RPCs in this order:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "RPC1 --&gt; RPC2 --&gt; RPC3",
  "lines_of_code": 1,
  "id": 150619,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MTksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--524530aa666ec7f321910f783db9564ef1825240f36a4dcef5554ef990003b64",
  "settings": {
    "is_hidden": false
  }
}
```

### Order Between Actor and Subobjects

The order of RPC execution on the receiving machine is respected for all RPCs called on an actor and its subobjects. For example, if the sending machine sends:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "AActor* MyActor;\n\n    // Valid MyActor pointer\n    MyActor-&gt;RPC1();\n    MyActor-&gt;SubObject1-&gt;RPC2();\n    MyActor-&gt;SubObject2-&gt;RPC3();\n    MyActor-&gt;RPC4();",
  "lines_of_code": 7,
  "id": 150620,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MjAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--1adb96cc2e4c31904a50fd55aad092541e1b35ebcc7477489ed329d350da077a",
  "settings": {
    "is_hidden": false
  }
}
```

the execution order on the receiving machine is:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "RPC1 --&gt; RPC2 --&gt; RPC3 --&gt; RPC4",
  "lines_of_code": 1,
  "id": 150621,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MjEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--55e7b197ede52f55bd1d11c9ee3ee62dfa6eaaaa1c492e4807b48d3d85d96a50",
  "settings": {
    "is_hidden": false
  }
}
```

### Unreliable Versus Reliable Ordering

The order of RPC execution between unreliable and reliable RPCs can seem preserved, but this is never guaranteed. When no packet loss or packet reordering occurs, the execution order between unreliable and reliable is the same on the receiving machine as on the sending machine. Consider the following example of RPC call order on the sending machine:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "AActor* MyActor;\n\n    // Valid MyActor pointers\n    MyActor-&gt;ClientReliableRPC1();\n    MyActor-&gt;ClientUnicastUnreliableRPC2();\n    MyActor-&gt;ClientReliableRPC3();",
  "lines_of_code": 6,
  "id": 150622,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MjIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--43e600e17061fafd2d225ced91d922c1726a769427f195df23756a0c039e7fd9",
  "settings": {
    "is_hidden": false
  }
}
```

It is possible that if no packet loss or reordering occurs, the receiving machine executes the RPCs in this order:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "RPC1 --&gt; RPC2 --&gt; RPC3",
  "lines_of_code": 1,
  "id": 150623,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MjMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--bb7791d2afd03f680063f51b4641ee3a407349a4effaef9f9714ca41e3968fa1",
  "settings": {
    "is_hidden": false
  }
}
```

If `RPC1` is in an individual packet that is dropped or reordered, the receiving machine executes:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "RPC2 --&gt; RPC1 --&gt; RPC3",
  "lines_of_code": 1,
  "id": 150624,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MjQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--6d0b1d949bb1321e5913a317897c1a0a0414d72b6d4073ebebfae9a009982286",
  "settings": {
    "is_hidden": false
  }
}
```

If `RPC2` is in an individual packet that is dropped, the receiving machine executes:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "RPC1 --&gt; RPC3",
  "lines_of_code": 1,
  "id": 150625,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MjUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--80e1fc119c8349312b91e8716ba8bebd4a11255b3ddba5b744778c9fda464bad",
  "settings": {
    "is_hidden": false
  }
}
```

In this last case, `RPC2` is dropped and never executed on the receiving machine since it is unreliable.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "There should be no scenario in which unreliable <code>RPC2</code> is executed after <code>RPC3</code>. If the packet containing <code>RPC2</code> is reordered and arrives later than <code>RPC3</code>, it is ignored on reception.",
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

### Multicast Versus Unicast Ordering

Multicast RPC ordering is more complicated since UE's replication system does not always preserve the call order between multicast RPCs and unicast RPCs.

#### Multicast is Reliable

The call order between reliable multicasts and other reliable unicast RPCs is preserved. For example, if the following functions are called in this order on the sending machine:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "MyActor-&gt;MulticastReliableRPC1();\n    MyActor-&gt;UnicastReliableRPC2();\n    MyActor-&gt;UnicastReliableRPC3();\n    MyActor-&gt;MulticastReliableRPC4();",
  "lines_of_code": 4,
  "id": 150626,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MjYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--0c4b8b43353d17f6537199ca92a0168e1752ad28cc69076af086405aaa563bac",
  "settings": {
    "is_hidden": false
  }
}
```

then the receiving machine or machines execute the RPCs in this order:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "RPC1 --&gt; RPC2 --&gt; RPC3 --&gt; RPC4",
  "lines_of_code": 1,
  "id": 150627,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MjcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--af676ad85b94f4bb62a25f34fdeb9249c2176ca3442fa70d8a940243bd75d181",
  "settings": {
    "is_hidden": false
  }
}
```

Remember that the ordering of unreliable `RPC3` is not deterministic and it could be executed earlier or not at all.

#### Multicast is Unreliable

Unreliable multicasts never preserve their call order between other unicasts and reliable multicasts. For example, if the following RPCs are called in this order on the sending machine:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "MyActor-&gt;MulticastUnreliableRPC1();\n    MyActor-&gt;UnicastReliableRPC2();\n    MyActor-&gt;MulticastUnreliableRPC3();\n    MyActor-&gt;UnicastUnreliableRPC4();",
  "lines_of_code": 4,
  "id": 150628,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MjgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--db9bcaaebb6cd894a5c8cfb232f0e5bfc1a8ce3ee1d06a70981fd679d4bcb32d",
  "settings": {
    "is_hidden": false
  }
}
```

then the receiving machine or machines execute the RPCs in this order:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "RPC2 --&gt; RPC4 --&gt; RPC1 --&gt; RPC3",
  "lines_of_code": 1,
  "id": 150629,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MjksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--b43a76ca36c6346f1663cb4c11837b3a3d1104326af66213bd1cfb1a5f0fe81a",
  "settings": {
    "is_hidden": false
  }
}
```

`RPC1` and `RPC3` are queued and serialized last because they are unreliable multicast RPCs. This means unicasts are executed first, and unreliable multicasts are executed last. The rules governing dropped, unreliable unicast RPCs also apply here.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If <code>RPC2</code> is in an individual packet that is dropped or reordered, the receiving machine executes the RPCs in the following order:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "code_snippet",
      "description": "",
      "snippet_type": "cpp_programming",
      "title": "",
      "code_preview": "RPC1 --&gt; RPC3 --&gt; RPC2 --&gt; RPC4",
      "lines_of_code": 1,
      "id": 150630,
      "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MzAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--64778cbdd2d7e6e9278f696fed8bed2141737f72dc8f6e6f4679df729b4606e3",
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

### RPC Send Policy

It is possible to assign RPCs an explicit send policy that affects the ordering of RPCs. This can be done by specifying an `ERemoteFunctionSendPolicy`. For more information about RPC send policies, see the [Remote Procedure Call](https://dev.epicgames.com/documentation/unreal-engine/remote-procedure-calls-in-unreal-engine?application_version=5.5) documentation.

#### Force Send

An RPC with the `ERemoteFunctionSendPolicy::ForceSend` policy changes the order of unreliable multicast RPCs and prevents them from being queued. The following is an example:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "MyActor-&gt;ForceSendMulticastUnreliableRPC1();\n    MyActor-&gt;UnicastReliableRPC2();\n    MyActor-&gt;MulticastUnreliableRPC3();\n    MyActor-&gt;UnicastUnreliableRPC4();",
  "lines_of_code": 4,
  "id": 150631,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MzEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--e62b9be11cf7acc31ef161ddb3262ea17e4ea167f0666f0dd9bda1cc27880e41",
  "settings": {
    "is_hidden": false
  }
}
```

The clients execute these RPCs in the following order:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "RPC1 --&gt; RPC2 --&gt; RPC4 --&gt; RPC3",
  "lines_of_code": 1,
  "id": 150632,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MzIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--7764b0fc1c1715b8dffcbcd934e0a91f0239d40077a2cb906abc2200dfb88f31",
  "settings": {
    "is_hidden": false
  }
}
```

#### Force Queue

An RPC with the `ERemoteFunctionSendPolicy::ForceQueue` policy does not respect the call order except with other `ForceQueue` RPCs and unreliable multicasts. The following is an example:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "MyActor-&gt;ForceQueueRPC1();\n    MyActor-&gt;UnicastReliableRPC2();\n    MyActor-&gt;MulticastUnreliableRPC3();\n    MyActor-&gt;UnicastUnreliableRPC4();",
  "lines_of_code": 4,
  "id": 150633,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MzMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--1807fe6cedc3dcbea1d42884830b36e20e86ed406cf571475e69f03b5cd13812",
  "settings": {
    "is_hidden": false
  }
}
```

The clients execute these RPCs in the following order:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "RPC2 --&gt; RPC4 --&gt; RPC1 --&gt; RPC3",
  "lines_of_code": 1,
  "id": 150634,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MzQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--51e71c8e5e6d084597dd115242a31580cc477c2b8b758d70127fe2e40569d757",
  "settings": {
    "is_hidden": false
  }
}
```

## Order Between RPCs and Actor Properties

It is also important to understand the order between RPC executions and when replicated property updates are applied. In this case, the following rules apply:

- RPCs are executed first.
- Properties are updated second.
- Property updates are sent as a single, unreliable data block.

The bunch payload is constructed as follows:

- Non-queued RPCs are serialized.
- Replicated property data is serialized.
- Queued RPCs are serialized.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "It is possible that a replicated variable written from inside an RPC might get lost and overwritten immediately by unprocessed property updates.",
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

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "An exception to this rule is unreliable multicast RPCs since they are queued at the call site and always serialized last. This means they are executed <em>after</em> property updates are applied.",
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

The following is an example:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "MyActor-&gt;ReliableRPC1();\n    MyActor-&gt;bReplicatedVar1 = true\n    MyActor-&gt;MulticastUnreliableRPC2();\n    MyActor-&gt;bReplicatedVar2 = true;\n    MyActor-&gt;ReliableRPC3();",
  "lines_of_code": 5,
  "id": 150635,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MzUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--0013857bf9187ee7e320d8a33b1dd415c16b02d058a9c3962de08744c8a4480d",
  "settings": {
    "is_hidden": false
  }
}
```

The remote machine or machines execute these in the following order:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "RPC1 --&gt; RPC3 --&gt; Var1 &amp;&amp; Var2 --&gt; RPC2",
  "lines_of_code": 1,
  "id": 150636,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MzYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--e1490387a06e2b3266f32c83633cc971142b849a1c02c10772bb3b90a83c9bab",
  "settings": {
    "is_hidden": false
  }
}
```

The following is another example of property updates mixed with RPCs:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "MyActor-&gt;ReliableRPC1();\n    MyActor-&gt;bReplicatedVar1 = true\n    MyActor-&gt;MulticastUnreliableRPC2();\n    MyActor-&gt;bReplicatedVar2 = true;\n    MyActor-&gt;ReliableRPC3();",
  "lines_of_code": 5,
  "id": 150637,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MzcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--5c7bf7ab4965a410bccd8ef3817027f6c1bafea0110db0575f3c80d449507eb0",
  "settings": {
    "is_hidden": false
  }
}
```

Suppose that the property update is dropped, then the receiving machine or machines execute the RPCs and property updates in the following order:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "RPC1 --&gt; RPC3 --&gt; RPC2\n    // After the next update\n    Var1 &amp;&amp; Var2",
  "lines_of_code": 3,
  "id": 150638,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MzgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--98e8eeafdb7e16cd6cc77a10150df0bd41d0dd46a112839c0435b1dbeb3b11a6",
  "settings": {
    "is_hidden": false
  }
}
```

Another scenario, where only the reliable RPC1 is dropped, results in the following execution order on the receiving machine or machines:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "Var1 &amp;&amp; Var2 --&gt; RPC2 --&gt; RPC1 --&gt; RPC3",
  "lines_of_code": 1,
  "id": 150639,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxNTA2MzksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNzoxOCswMDowMCJ9--353546856872cc92e5abe7e59cf8d7626919b4bb3151623ff891392cc841974e",
  "settings": {
    "is_hidden": false
  }
}
```

## Test Gameplay Code with Unreliable RPCs

If you are creating or relying on code that is replicated using unreliable RPCs, it is a good idea to force them to be dropped and see how your systems react. For more information about how to do this by emulating poor network conditions, see the [Using Network Emulation](https://dev.epicgames.com/documentation/unreal-engine/using-network-emulation-in-unreal-engine?application_version=5.8) documentation.
