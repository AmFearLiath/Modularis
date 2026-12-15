# Modularis – Vollständiger Ziel-Modulkatalog

**Status:** Produktplanung. Einträge sind Kategorien und Modulideen, keine implementierten Pakete oder vollständig feste Paketgrenzen. Jeder Eintrag wird selbstständig installierbar, soweit die Architektur-/Abhängigkeitsprüfung dies sinnvoll erlaubt. Alle Module unterliegen [SDK](standard.md), [Dokumentationsstandard](../documentation/standard.md), i18n, Herkunft, Testing und Update-Regeln.

## Core-nahe Infrastruktur (modular, soweit technisch möglich)
Module Registry, Dependency Resolver, Capability Registry, Service Registry, Event Bus, Schema Registry, Command Registry, UI Contribution Registry, Permission Manager, Provenance Manager, Configuration Manager, Storage Providers, Project Manager, Workspace Manager, Data Manager, Localization Manager, Security Manager, Logging Manager, Metrics/Performance Manager, Backup Manager, Migration Manager, Version Manager, Release Manager, Update Manager, Documentation Manager.

## Runtime und Technik
Rendering 2D, Rendering 3D, Physics 2D, Physics 3D, Input, Controller, Camera, Scene, Audio Runtime, Animation Runtime, Particle System, VFX, Materials, Shaders, Lighting, Shadow, Navigation, Pathfinding, Spatial Index, Collision, World Streaming, Procedural Textures, Weather, Time, Seasons, Simulation, Savegame Runtime, Networking, Multiplayer, Headless Server, Replay, Debugging, Profiling, Device/Platform Adapters.

## Gameplay
Character, Character Attributes, Character Progression, Inventory, Equipment, Items, Loot, Crafting, Recipes, Durability, Upgrades, Combat, Projectiles, Status Effects, Damage Formula, Magic, Skills, Talents, Abilities, Mastery, Companions, Pets, Mounts, Animals, Creature Genetics, Breeding, Husbandry, Bestiary, Research, Technology, Gathering, Farming, Fishing, Hunting, Survival, Needs, Economy, Trading, Currency, Markets, Production, Logistics, Automation, Construction, Building, Settlement, Territory, Population, Intelligent NPCs, NPC Schedules, Relationships, Factions, Reputation, Dialogue, Story, Quests, Encounters, Bosses, Progression/Unlocks, Vehicles, Travel, Transport Networks, Achievements, Statistics, Minigames, AI Behavior, Navigation Behaviors.

## Nexforge – Editor- und Manager-Module
Project Manager, Module Manager, Asset Manager, Animation Manager, Entity Manager, Item Manager, Creature Manager, NPC Manager, Character Studio, Creature Studio, 3D Studio, Scene Editor, Material Studio, Shader Studio, Texture Studio, Animation Studio, Building Studio, Interior Studio, Dungeon Studio, Audio Studio, Effect Studio, Cinematic Studio, UI Studio, Theme Studio, Visual Logic Studio, Story Manager, Dialogue Studio, Quest Studio, Progression Studio, Talent Studio, Research Studio, Economy Studio, Formula Studio, Rule Editor, Recipe Studio, Localization Studio, Data Exchange Studio, User Manager, Savegame Manager, Content Manager, Template Manager, Mod Manager, Testing Studio, Simulation Studio, Balance Studio, Dependency Inspector, Reference Inspector, Accessibility Studio, Publishing Studio, Documentation Center, Collaboration Manager, Task Manager, Version/Backup/Update Center.

## Worldweaver – optional kombinierbare Module
Planet Generator, Continent Generator, World Map Editor, Region Editor, Province Editor, Terrain Editor, Heightmap Editor, Climate Generator, Biome Generator, River Generator, Ocean/Coast Generator, Vegetation Generator, Resource Generator, Road/Path Generator, City Generator, Village Generator, Settlement Editor, District Generator, Infrastructure Generator, Building Generator, Interior Generator, Population Generator, Cave Generator, Dungeon Generator, Dungeon Editor, Underworld Editor, Multi-Level Editor, Instance Generator, Space/Star System Generator, Transport Network Editor, World History Generator, Seed Manager, Rule Editor, Generator Pipeline, Navigation Generator, World Validator, 2D/3D World Preview, Import/Export Adapters.

## Story/Content (eigenständige optionale Module)
Story Manager (Storygraph, Akte, Kapitel, Chronologie, Ereignisse, Figuren, Lore, Weltzustände), Dialogue, Quest, Narrative Validation, Cinematics, Consequence/Choice, Content Packs, Localization Content, Public Wiki Exports.

## Nutzer, Teams und Plattform
Identity, Authentication Providers, User Manager, Role/Permission Policies, Team Manager, Organization Manager, Agent Identity, Service Accounts, Moderation, Audit Log, Privacy/Consent, Community, Forum, Player Portal, Character Profiles, Web Studio, CMS, Wiki, News, Leaderboards, Analytics, Bug Tracker, Feedback, Support Desk, Server Manager, Status Page, API Gateway, Discord Integration.

## Daten, Import/Export und Migration
Data Exchange Framework, JSON, CSV, XML, YAML, GLTF/GLB, OBJ, FBX (nur wenn rechtlich/technisch geklärt), PNG/JPEG/WebP, WAV/OGG, MIDI, Savegame Import/Export, World Import/Export, Azgaar Connector (optional), Project Packaging, Asset Pipeline, Content Pack Import/Export, Batch Import, Format Mapping, Referential Integrity, Backup, Migration, Compatibility Adapters.

## AI und Automatisierung
AI Provider Gateway, Provider OpenAI, Provider Anthropic, Provider Google Gemini, Provider Ollama, Provider LM Studio, Custom/OpenAI-compatible Provider, Model Manager, Agent Manager, Agent Profiles, Context Manager, Memory Manager, Tool Registry, Permission Manager, Task Manager, Orchestrator, AI Workflow Studio, Review Manager, AI Assistant Panel, Budget Manager, Audit Monitor, Evaluation Manager, MCP Adapter, Documentation Provider, AI Translation, AI QA, AI Simulation.

## Themen, Erweiterungen, Release
Theme Runtime, Theme Studio, Theme SDK, Design Tokens, Theme Package Manager, Mod SDK, Plugin SDK, Extension Registry, Content Packs, Project Templates, Package Signing/Verification, GitHub Provider, Repository Manager, Release Discovery, Release Builder, Update Planner, Download/Integrity, Staging, Compatibility, Migration, Rollback, Changelog, Update History, Publishing Targets, Marketplace (spätere Option).

## Integrationen als eigene Module
Research × Breeding; Mounts × Inventory; Quest × Story; Quest × Progression; Economy × Production; Story × Worldweaver; User × Player Portal; Items × Wiki; AI Tool × jedes entsprechend freigegebene Editor-API. Integrationen sind separat versioniert und getestet; keine magisch automatisch entstehenden Funktionen.

## Priorisierung
**P0:** Core, Modulstandard, Projekt-/Schema-/Data-Verträge, Documentation, i18n, Provenance, Security.
**P1:** Nexforge Shell, Module/Asset/Project Manager, Data Exchange Basis, Tool Registry, erstes Referenzmodul.
**P2:** Worldweaver-Grundmodule, Story/User, Audio/Building, AI Provider und Agenten.
**P3:** größerer Gameplay-Katalog, Web, Multiplayer, Marketplace. Siehe [Roadmap](../roadmap.md).
