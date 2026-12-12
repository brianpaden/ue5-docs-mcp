# Online Subsystem

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/online-subsystem-in-unreal-engine

> Application Version: 5.8

The **Online Subsystem** and its interfaces provide a common way to access the functionality of online services such as Steam, Xbox Live, Facebook, and so on. When working on a game that ships on multiple platforms, or with support for multiple online services, the Online Subsystem ensures that the only changes developers need to make are configuration adjustments for each supported service.

## Design Philosophy

The Online Subsystem is fundamentally designed to handle asynchronous communication with a variety of online services. Since network connection speeds, server delays, and the running times of backend services are all unknown to the local machine, interactions with these systems take an unpredictable amount of time. To deal with this, the Online Subsystem uses [Delegates](https://dev.epicgames.com/documentation/unreal-engine/delegates-and-lambda-functions-in-unreal-engine?application_version=5.8) for all remote operations and guarantees that those Delegates will be called whenever a supported, asynchronous feature is used. In addition to providing the ability to respond to requests as they finish, and query in-flight requests. Delegates also provide a single code path to follow, removing the need for developers to write custom code to catch different success or failure conditions.

Modular, service-specific interfaces group supported features together. For example, the Friends Interface handles everything related to friends lists, the Achievements Interface handles listing, checking, and awarding Achievements, and so on. Interfaces exist for each feature group on each online service that supports it, although specific functions that a service does not support may simply return `false`. This design ensures that developers can write the same code for all online services.

At a higher level, more complex operations use the [Online Asynchronous Task Manager](https://api.unrealengine.com/INT/API/Plugins/OnlineSubsystem/FOnlineAsyncTaskManager/index.html) to support sequential tasks, or tasks that run on different threads. Asynchronous tasks can describe their dependencies, enabling unrelated tasks to run independently and in parallel, while sequential tasks run serially. All interfaces within the Online Subsystem schedule tasks in this fashion to preserve consistency of operation.

## Basic Structure and Usage

The base module, `OnlineSubsystem`, defines and registers service-specific modules with the Engine. During initialization, the Online Subsystem will try to load the default online service module specified in the "Engine.ini" file. All access to an online service will go through this module.

```
	[OnlineSubsystem]
	DefaultPlatformService=<Default Platform Identifier>
```

If successful, the default online subsystem will be available via the static accessor when no parameter is specified.

```
	static IOnlineSubsystem* Get(const FName& SubsystemName = NAME_None)
```

Additional services load on-demand, when calls to this function request them. Invalid identifiers or failures to load the module will gracefully return `null`.

## Interfaces

The following interfaces are included in the Online Subsystem.

Some interfaces exist only for certain online services, depending on what functionality each service supports.

| Interface | Feature Group Description |
| --- | --- |
| [Achievements](https://dev.epicgames.com/documentation/unreal-engine/online-subsystem-achievements-interface-in-unreal-engine?application_version=5.8) | Listing all achievements in a game, unlocking Achievements, and checking your own unlocked Achievements and those of other users. |
| [External UI](https://dev.epicgames.com/documentation/unreal-engine/online-subsystem-external-ui-interface-in-unreal-engine?application_version=5.8) | Opening the built-in user interfaces for specific hardware platforms or online services. In some cases, services grant access to certain core features exclusively through this interface. |
| [Friends](https://dev.epicgames.com/documentation/404) | Anything related to friends and friends lists, such as adding users to your friends list, blocking and unblocking users, and listing players you have recently met online. |
| [Leaderboard](https://dev.epicgames.com/documentation/unreal-engine/online-subsystem-leaderboard-interface-in-unreal-engine?application_version=5.8) | Accessing online leaderboards, including registering your own scores (or times), and checking leaderboards for scores from your friends list or players around the world. |
| [Online User](https://dev.epicgames.com/documentation/unreal-engine/online-subsystem-user-interface-in-unreal-engine?application_version=5.8) | Collecting metadata about a user. |
| [Presence](https://dev.epicgames.com/documentation/unreal-engine/online-subsystem-presence-interface-in-unreal-engine?application_version=5.8) | Setting the way that a user's online status will appear to other users, such as "Online", "Away", "Playing a game", and so on. |
| [Purchase](https://dev.epicgames.com/documentation/unreal-engine/online-subsystem-purchase-interface-in-unreal-engine?application_version=5.8) | Making in-game purchases and reviewing the history of past purchases. |
| [Session](https://dev.epicgames.com/documentation/unreal-engine/online-subsystem-session-interface-in-unreal-engine?application_version=5.8) | Creating, destroying, and managing online game sessions. Also includes searching for sessions and matchmaking systems. |
| [Store](https://dev.epicgames.com/documentation/404) | Retrieving the categories and specific offers available for in-game purchase. |
| User Cloud | Provides the interface for per user cloud file storage. |
| [Voice Chat (EOS)](https://dev.epicgames.com/documentation/unreal-engine/voice-chat-interface-in-unreal-engine?application_version=5.8) | Using Epic Online Services as a Voice Chat provider. |
