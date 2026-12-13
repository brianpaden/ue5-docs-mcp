# Performance and Optimization

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/performance-and-optimization-for-mobile-in-unreal-engine

> Application Version: 5.8

Tools and best practices for optimizing the performance of mobile content.

Many mobile devices have significant hardware limitations compared with desktop hardware and game consoles, especially in terms of compatibility with graphics features. To address this, **Unreal Engine** has an alternate rendering path for mobile devices. This rendering path uses simplified or performance-oriented models for many of Unreal Engine's rendering features, such as shadows and textures, and it removes many unsupported post-processes. The guides in this section provide details about configuration options and features in the mobile renderer.

This section contains guidelines that can be applied to any mobile project. To learn about testing, debugging, and optimizing performance on a specific mobile platform only, see the [Android](android-support-for-unreal-engine.md) or [iOS](ios-ipados-and-tvos-in-unreal-engine.md) sections of Unreal Engine's mobile development documentation.

- [Performance Guidelines for Mobile Devices](performance-guidelines-for-mobile-devices-in-unreal-engine.md) — Optimizing content and features for mobile games.

- [Unreal Insights on Android Devices](how-to-use-unreal-insights-to-profile-android-games-for-unreal-engine.md) — Step-by-step guide for attaching the Unreal Insights profiler to an Android application running on a test device.

- [Using Oodle](using-oodle-in-unreal-engine.md) — An introduction to using Oodle compression solutions in Unreal Engine.

- [PSO Caches](https://dev.epicgames.com/documentation/unreal-engine/optimizing-rendering-with-pso-caches-in-unreal-engine?application_version=5.5) — Record the GPU states for your application in advance to optimize rendering.

- [Mesh Auto-Instancing on Mobile](using-mesh-auto-instancing-on-mobile-devices-in-unreal-engine.md) — How to enable mesh auto-instancing on mobile.

- [Customizing Device Profiles and Scalability for Android](customizing-device-profiles-and-scalability-in-unreal-engine-projects-for-android.md) — A reference for device profile rules and scalability settings.

- [Animation Budget Allocator](animation-budget-allocator-in-unreal-engine.md) — System for constraining the time taken for animation data by dynamically throttling Skeletal Mesh Component ticking.

- [Android Configuration Rules System](using-the-android-configuration-rules-system-in-unreal-engine.md) — Taking a look at using the Android Configuration Rules System in your UE projects.
