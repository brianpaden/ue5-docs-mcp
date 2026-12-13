# Mobile Platform Integrations

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mobile-platform-integrations-in-unreal-engine

> Application Version: 5.8

Implement common mobile services, such as achievements, notifications, and in-app purchases.

Mobile applications rely on **platform services** (sometimes called **platform features**) to extend what a game can do outside of the game itself. These are capabilities that iOS, Android, and their app stores provide to your app:

- Player achievements and leaderboards to drive engagement.
- In-game ads to deliver monetized content.
- In-app purchases to connect players to the storefront.
- Local notifications to reach players through the OS.

To integrate these services into an Unreal Engine project, you can configure mobile **plugins** to connect Unreal Engine to the native SDKs that Google Play and Apple Game Center provide. These plugins are self-contained packages that wrap a third-party SDK and expose its functionality to your Blueprints and C++ code.

To wire plugins into the native Android or iOS build, Unreal Engine uses the **Unreal Plugin Language (UPL)**. UPL is an XML-based scripting system that lets plugins declare their platform-specific build requirements, such as adding permissions to an Android manifest, injecting Gradle dependencies, or linking iOS frameworks at package time.

The guides in this section cover integrating these platform services into your Unreal Engine projects.

- [Unreal Plugin Language](using-the-unreal-plugin-language-for-mobile-projects-in-unreal-engine.md) — UPL is a simple XML-based language for manipulating XML and returning strings.
- [Using In-App Purchases](using-inapp-purchases-in-unreal-engine-projects-for-mobile-devices.md) — Using in-app purchases to offer additional paid content for your game.
- [Using In-Game Ads](using-in-game-ads-in-unreal-engine-projects-on-mobile-platforms.md) — Using in-game advertisements to monetize your game.
- [Using Mobile Service Achievements](using-achievements-in-mobile-applications-in-unreal-engine.md) — Using Mobile Achievements to increase player engagement.
- [Using Mobile Service Leaderboards](using-mobile-service-leaderboards-in-unreal-engine-projects-for-mobile-devices.md) — Using Mobile Service Leaderboards in your game.
- [Local Notification For Android and iOS](local-notifications-for-android-and-ios-in-unreal-engine.md) — Product documentation including reference and guides for Unreal Engine 4
