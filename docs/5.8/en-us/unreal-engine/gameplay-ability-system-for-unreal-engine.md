# Gameplay Ability System

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/gameplay-ability-system-for-unreal-engine

> Application Version: 5.8

The **Gameplay Ability System** is a framework for building attributes, abilities, and interactions that an [Actor](https://dev.epicgames.com/documentation/unreal-engine/actors-in-unreal-engine?application_version=5.8) can own and trigger. The system is designed to be adapted to a wide variety of [Gameplay-Driven](https://dev.epicgames.com/documentation/unreal-engine/data-driven-gameplay-elements-in-unreal-engine?application_version=5.8) projects such as **Role-Playing Games**(RPGs), **Action-Adventure** games, and **Multiplayer Online Battle Arenas** games(MOBA).

With the Gameplay Ability System, you can:

- Use the [Ability System Component](https://dev.epicgames.com/documentation/unreal-engine/gameplay-ability-system-component-and-gameplay-attributes-in-unreal-engine?application_version=5.8). The Ability System Component includes all the base functionality that an [Actor Component](https://dev.epicgames.com/documentation/unreal-engine/components-in-unreal-engine?application_version=5.8) implements.
- The Ability System Component implements its own [Interface](programming-and-scripting/programming-language-implementation/unreal-engine-reflection-system\Interfaces) to access and interact with the framework of the Gameplay Ability System.
- Create active or passive [Gameplay Abilities](https://dev.epicgames.com/documentation/unreal-engine/gameplay-ability-system-for-unreal-engine?application_version=5.8), for Actors that coordinate with your project's gameplay mechanics, [visual effects](https://dev.epicgames.com/documentation/unreal-engine/creating-visual-effects-in-niagara-for-unreal-engine?application_version=5.8),[animations](https://dev.epicgames.com/documentation/unreal-engine/animating-characters-and-objects-in-unreal-engine?application_version=5.8), [sounds](https://dev.epicgames.com/documentation/unreal-engine/working-with-audio-in-unreal-engine?application_version=5.8), and other data-driven elements.
- Use [Attributes and Attribute Sets](https://dev.epicgames.com/documentation/unreal-engine/gameplay-attributes-and-attribute-sets-for-the-gameplay-ability-system-in-unreal-engine?application_version=5.8) that store, calculate, and modify your gameplay-related values as they interact with the Gameplay Ability System.
- Change Attributes with [Gameplay Effects](https://dev.epicgames.com/documentation/unreal-engine/gameplay-effects-for-the-gameplay-ability-system-in-unreal-engine?application_version=5.8) that provide a method to directly modify attribute values with your project's design. Gameplay Effects contain Gameplay Effect Components that determine how a Gameplay Effect behaves.
- [Ability Tasks](https://dev.epicgames.com/documentation/unreal-engine/gameplay-ability-tasks-in-unreal-engine?application_version=5.8)(`UAbilityTask`) are a specialized form of a Gameplay Task class that work with Gameplay Abilities. Games that use the Gameplay Ability System usually include a variety of custom Ability Tasks which implement their unique gameplay features. They perform asynchronous work during a Gameplay Ability's execution, and have the capability to affect execution flow by calling Delegates in native C++ code or moving through one or more output execution pins like [Blueprints](https://dev.epicgames.com/documentation/unreal-engine/blueprints-visual-scripting-in-unreal-engine?application_version=5.8).

Using this system, you can create abilities like a single attack, or add more complexity like a spell that triggers many status effects depending on data from the user and the targets.

## Valley of the Ancient Sample

Echo's charge and attack animation and their walking animation are examples of a Gameplay Ability.

See the [Valley of the Ancient Sample](https://dev.epicgames.com/documentation/unreal-engine/valley-of-the-ancient-sample-game-for-unreal-engine?application_version=5.8) for additional features.

### Walking Animation Example

[Video: V_Vww0Vi](https://dev.epicgames.com/community/api/cms/videos/V_Vww0Vi/embed.html)

### Charge Attack Example

[Video: V_GUXuEi](https://dev.epicgames.com/community/api/cms/videos/V_GUXuEi/embed.html)

## Topic Directory

- [Related Document](en-us/unreal-engine/gameplay-ability-system-for-unreal-engine.md)
