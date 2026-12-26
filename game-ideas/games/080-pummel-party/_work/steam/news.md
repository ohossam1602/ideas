# Announcements and patch notes, app 880940
Source: https://store.steampowered.com/news/app/880940/ , read 2026-12-25. 45 posts, newest first.

## List
- 2024-09-25  Patch 1.14.1j
- 2024-09-02  Patch 1.14.1i
- 2024-08-27  Patch 1.14.1h
- 2024-08-14  Patch 1.14.1g
- 2024-08-08  Patch 1.14.1e
- 2024-08-05  Patch 1.14.1d
- 2024-08-02  Patch 1.14.1c
- 2024-08-01  Patch 1.14.1b
- 2024-07-31  Patch 1.14.1a
- 2024-07-28  Patch 1.14.1
- 2024-06-24  Patch 1.14.0d
- 2024-05-28  Patch 1.14.0c
- 2024-05-23  Patch 1.14.0b
- 2024-05-20  Patch Notes 1.14.0a
- 2024-05-19  Update 1.14 - Teams/Cosmetics
- 2024-02-07  Version 1.13.4f
- 2024-01-01  1.13.4d
- 2023-12-21  1.13.4c
- 2023-12-17  Update 1.13.4
- 2023-09-13  Patch 1.13.2
- 2023-08-31  Patch 1.13.1b
- 2023-08-30  Patch 1.13.1
- 2023-08-28  Update 1.13
- 2023-04-23  1.12.1n
- 2023-04-06  Version 1.12.1m
- 2023-03-26  1.12.1L
- 2022-12-08  Workshop Support Update
- 2021-04-15  Pummel Party Rivals update
- 2020-12-22  Pummel Party Winter Update
- 2020-06-25  New Map, New Minigames, Workshop Teaser plus more
- 2020-03-26  New Items, Translations, Minigames, Cosmetics and more
- 2019-12-19  Pummel Awards, Minigames, Rulesets, Game Statistics & More
- 2019-09-19  8 Players & Random Board Map Update
- 2019-06-25  Update 1.5.1
- 2019-05-17  Update 1.4.1
- 2019-04-02  Networking Update
- 2019-03-22  More New Minigames - Update 4
- 2019-03-01  New Minigames! - Update 3
- 2019-02-04  Upcoming Update & Future Plans
- 2018-12-20  Winter update has arrived!
- 2018-12-08  Upcoming Winter Update!
- 2018-10-30  Halloween Content Update!
- 2018-09-27  Patch 1.0.6 - Bot Jack's Lobotomy
- 2018-09-20  Pummel Party Released! & Future Updates
- 2018-08-11  Pummel Party Release Date

## Texts (long ones shortened)

### 2024-09-25  Patch 1.14.1j
1.14.1j
Changed
- Reverted the appearance of the 'Feathers' cape to how it was when first added. It was temporarily changed due to performance concerns but this has since been resolved!
- Players who are still alive at the end of Searing Spotlights are ranked by their remaining HP, rather than all tying for 1st place.

Fixed
- Fixed a bug causing custom names not to be deleted correctly if one of the custom names matched your Steam username.
- When using a controller, the options menu buttons (Back, Reset Defaults, Apply) can no longer be pressed while a control mapper popup window is open. This allows these inputs to be bound or used in the control mapper popup without also performing their primary options menu function.
- Fixed incorrect D-Pad icons for DualSense 2, DualSense 3 and DualSense 4 controllers.
- (Board Mods) Non-landable spaces are no longer counted when calculating the number of board spaces along a path.
- When the game needs to find the shortest path between two board spaces, pathing spaces and any space with the 'Can be landed on' property disabled are no longer counted, since they don't cost the player a step to pass over.
- This makes the following more predictable/sensible:
- The path the golden particle trail takes towards the goal.
- The path the rocket skewer takes.
- The graveyard space a player is spawned at (furthest from any goal).
- Some bot player AI choices.
- These affected features should be more intuitive if many pathing spaces are used by a board (e.g. the rocket or gold particle trail won't take a longer path anymore just because the shorter path had many pathing spaces along it).
- Fixed the player not tilting correctly when riding a rocket.
- Fixed the 'Gold' and 'Platinum' player colors appearing too bright. They now appear as they were when originally added.

### 2024-09-02  Patch 1.14.1i
1.14.1i
Added
- Added Brazilian Portuguese localization.
- Updates have been made to the existing localization for other languages.

Fixed
- The Star Crown hat no longer glows in the dark in Searing Spotlights.
- Fixed the Leave button on the loading screen while reconnecting not working for controllers.
- Fixed long names overlapping in the minigame score UI when playing in teams mode.
- Fixed some controller navigation issues in the options menu.

### 2024-08-27  Patch 1.14.1h
1.14.1h
Added
- Added a setting to change the split screen direction when playing in splitscreen mode.
- This setting will prioritise splitting the screen horizontally (current behaviour) or vertically (new).
- This setting is found on the option menu's 'General' tab.

Changed
- When playing a minigame in splitscreen, the camera views have been moved up slightly so that the player scores no longer cover the views of the players at the bottom of the screen.
- The online chat window now closes if you unfocus it by clicking elsewhere on the screen.
- When playing on a board with fewer possible spaces for the goal chest to spawn than goal chests enabled in the ruleset, a chest can respawn on the same space it was claimed from.

Fixed
- Fixed an issue causing reconnecting players to timeout when being re-added at the start of the turn if they reconnected after closing and opening the game.
- Fixed pallets sometimes not being flingable in Forklift Fling when playing online.
- Fixed the minigame choices shown when using the present item being incorrect for players that had reconnected to the game after a disconnect.
- Fixed dead players in Sharky Swim being able to escape or collect beacons if they had died in certain locations.
- Fixed the position of the "Spectate" button prompt in Acidic Atoll when using splitscreen.

### 2024-08-14  Patch 1.14.1g
1.14.1g
Changed
- Text should be clearer and more consistent across the game.
- Some of the game's text has changed font/size.
- Updated some icons in various menus and minigames.
- Minor UI changes and improvements.

Fixed
- Fixed the online chat failing to open via the bound keyboard key when a controller is connected and providing input.
- Fixed a respawn point on The Rift map placing players too close to the edge.
- Reduced lag in Sandy Search.

### 2024-08-08  Patch 1.14.1e
1.14.1e
Changed
- Added a cooldown to prevent players from spamming the chat in online games.
- Added a maximum character limit to the online chat.
- Any actions in the "Options > Controls" menu that don't have a binding set when the game is started or a controller is connected will be reset to their default binding.
- This fixes some of the new actions not being automatically bound to the correct buttons when updating from 1.14.0.

Fixed
- Fixed a bug causing saved games to fail to load correctly and cause heavy lag.
- This also fixes reconnecting to any games affected by this bug, so reconnecting should be more reliable now.
- Fixed lag spikes caused by sending messages via the online chat window that contained certain characters.
- Fixed some players experiencing broken or missing bindings on some unbindable actions. E.g. the "Add AI" button in the lobby when using a controller.
- Fixed a softlock introduced in 1.14.1d that could occur when opening a goal chest in an online game.

### 2024-08-05  Patch 1.14.1d
1.14.1d
Fixed
- Fixed an error that would cause mods to fail to load if the mod texture cache could not be read.
- Fixed an issue when playing with fake chests.
- The player who opened the real chest would continue to play their turn too soon, overlapping with the fake chests being placed back onto the board after the shuffle animation. This could cause the chest description UI to stay onscreen and potentially cause a softlock.

### 2024-08-02  Patch 1.14.1c
1.14.1c
Fixed
- Fixed mods not opening if they contain any files with a path longer than the Windows path length limit.
- Fixed the online chat window not stopping other inputs from affecting the game. For example, when the chat is open, typing will no longer cause things like the dice to be rolled, the map/inventory to open, the game to start from a lobby, etc.
- Fixed a visual issue with the lighting of the Pummel Awards Ceremony, where it would keep some of the lighting from the board map being played.

### 2024-08-01  Patch 1.14.1b
1.14.1b
Fixed
- Fixed missing controller glyphs for the PS5 DualSense controller.
- Fixed a freeze in the mod editor when trying to play or save a mod containing a weapon component.
- Reduced lag when explosion effects are playing in Mortar Mayhem.

### 2024-07-31  Patch 1.14.1a
1.14.1a
Fixed
- You can no longer load game save data from 1.14.0. This would cause various issues and was not intended to be possible.

This change will also clear any save data created in 1.14.1 over the last few days, as they may be corrupt if they were originally created in 1.14.0.

We are very sorry for the inconvenience.

### 2024-07-28  Patch 1.14.1
1.14.1

Hi all, we hope you're enjoying the recently added Teams mode and the new cosmetics!

This is a regular update focused on quality-of-life improvements. It mostly includes technical changes to allow players to reconnect to online games after disconnecting, along with faster mod installation and loading.

It also brings improved game saving and loading for 'Boardgame' games, the ability to save/load 'Minigame Only' games, and more granularity to keybinds and input remapping.

Added
Rejoining Online Games
- You can rejoin the last online game you were in if you are disconnected.
- When you disconnect from an online game, you will still be replaced by a bot as usual. If you reconnect to the game, you will take over from the bot at the start of the next turn to continue playing.
- A prompt will appear on the main menu asking if you'd like to rejoin.
- A button will also appear in the multiplayer menu to reconnect if the prompt on the main menu expires.
- You can only rejoin a game within 20 minutes of disconnecting.
- You will still be offered to reconnect even after closing the game and re-opening it.

Improved Game Save/Load
- 'Minigame Only' games are now saved and can be loaded from the Load Save menu.
- Improved saving/loading of games played on modded boards.
- If objects on the board are moved, rotated, scaled, destroyed, enabled/disabled, or colored, this will be remembered when re-loading a saved game.
- Any board spaces or board space connections that were enabled/disabled will also be remembered and restored after loading a save.
- Improved saving/loading of built-in boards.
- More data about the PummelTown Killer is saved/loaded.
- The layout of the maze in Winterglow is now saved/loaded.
- The direction of the board connections in The Rift are now saved/loaded.
- The state of the walls that appear on Overgrowth are saved/loaded.

Faster Mod Loading
- Faster mod discovery at startup
- The process of reading and loading basic data about which mods are installed when the game is first opened has been greatly sped up.
- A new popup has been added at the bottom of the screen to show mod data being loaded, rather than the list that would appear on the right side of the screen.
- Additionally, this new popup shows how many mods need to be loaded and the progress towards loading them.
- Improved load time when entering a game
- A new system to cache texture data from mods has been added. This results in much faster mod loads for any mods that have been played before.
- When loading a mod for the first time, it will take about as long as before.
- When loading a mod that has been played before, expect a reduction in load times.
- We've seen about a 50% reduction in load times on average for previously played mods, however, this will vary based on your hardware.
- Let us know if you see a difference! (Remember, the time to load a mod for the first time after this update will still take about as long as before, but subsequent plays should be faster to load)
- Reduced unnecessary memory usage of some mod loading steps. Some mods may see significant reductions in loading times.
- Other minor improvements have been made so mods should load slightly faster on some systems.
- Added a new 'Workshop' tab to the options menu.
- Here you can disable the new mod cache system if you don't want extra disk space to be used by mods. Mod loading times will be about as long as before this update with the cache disabled, so it's recommended to keep

### 2024-06-24  Patch 1.14.0d
1.14.0d

Changed
- Added a loading spinner that appears when searching for lobbies.
- There is now a three-second cooldown to the 'Refresh' button when searching for nearby lobbies.

Fixed
- Fixed weapon cache giving the wrong items after it has been claimed at least once if you had items disabled in the ruleset.
- Fixed players sometimes clipping through the floor or being set to a different Y position when returning to the board after the mid-game Pummel Awards.
- Fixed a case where teleporting multiple players at once in mod boards could end up with players overlapping.
- Fixed a specific Key space on the Rival Arena board that wouldn't give keys when landed on.
- Reverted a change to the scale/resolution of the cosmic cape material in the mod editor.

### 2024-05-28  Patch 1.14.0c
1.14.0c
Changed
- Points awarded from certain minigames are now awarded in multiples of 10 instead of powers of 2.
- The power of 2 scoring was used with teams to avoid the situation where a team would not place first even though someone in the team placed first in the minigame.
- With points now using multiples of 10, it is possible for a team to not place first even if a member of the team is the first to complete the minigame objective. It is now up to all players on the team to contribute enough points by completing the minigame objective before players on other teams to ensure their team wins.

Fixed
- Fixed players incorrectly being given extra copies of the last item they had won from a previous minigame when they didn't actually win anything in the most recent minigame.
- You can no longer use the Arcade Machine against teammates when friendly fire is enabled in the ruleset.
- Fixes to the gold particles that follow the shortest path to the goal chest:
- The particles will now include 'Jump'-type connections when finding the shortest path, and they will travel across a 'Jump' connection.
- The particles will now stop at a teleport connection if it is the best path, rather than ignoring it and continuing down a worse or longer path.
- The particles should no longer get caught in a loop instead of following a valid path to the goal chest.
- Disabled a debugging layer that was left on in some minigames causing colored boxes to appear around players when using a controller.
- Improved error handling for corrupted save data.

### 2024-05-23  Patch 1.14.0b
1.14.0b

Fixed
- Fixed the Hardhat cosmetic not appearing in the Hats tab of the unlocks screen.
- Fixed Reaper spaces that were covered by either the chest or weapons cache showing as unclaimed instead of using the color of the player who had claimed that space.
- Fixed some players, when using a controller, not being able to press L/R to set a different hat, cape or color in the lobby slot appearance menu.
- Fixed a situation where in an offline game, local players would be named the host player's name plus a number, instead of "Player" and a number as was shown in the lobby.
- (Mods) Fixed the Spawn Effect action not working with the advanced target set to a Transform. This would cause a softlock in board mods.
- (Minigame Mods) Player scores will no longer go negative if they exceed the maximum value of 32767.

### 2024-05-20  Patch Notes 1.14.0a
1.14.0a Patch Notes
- Fix mod minigame third person camera colliding with triggers.
- Fix fireballs in 'Magma & Mages' minigame not colliding.
- Fix offset and positioning of third person camera in mod minigames.
- Improve web cape texture.

If you are experiencing any other issues in the latest patch please do the following:-

1. Run the game until the issue occurs.
2. Close the game.
3. Navigate to "%appdata%/../LocalLow/Rebuilt Games/Pummel Party/" (without the qoutation marks) in windows explorer.
4. Send the Player.log and Player-prev.log files to Info@RebuiltGames.com

### 2024-05-19  Update 1.14 - Teams/Cosmetics
1.14.0
Hats! Capes! Player colors! We've got it! This update comes with over 30 new cosmetics to unlock.
And what better way to show off your new look than by teaming up with friends to go head-to-head in the new Teams mode. Join your friends in teams of 2-4 players to battle it out in familiar boards and minigames with a new twist!

Cosmetics and Loadouts
The unlocks screen has been expanded with more than just capes. You can now unlock new hats and player colors too.

New Cosmetics
15+ new hats, 10+ new capes and 8 new player colors to unlock. We're sure many of you have been waiting to spend the hundreds of goblets you've saved up, and now's your chance!

While many of the new cosmetics require goblets to unlock, some require a new currency: crowns. You earn a crown every time you or your team places 1st in a minigame.

Finally, some of the new items are tied to Steam achievements. Head to the Unlock screen's "Achievement Rewards" tab to see if you have anything waiting to be claimed.

Loadouts
A new way to save a set of cosmetics and quickly equip them from the lobby in one go! Use the loadouts screen to select a hat, skin, cape and preferred player color, then whenever you're in a lobby you can select it from the "Appearance" page. While in a lobby, you can always swap out different cosmetics without affecting the selected loadout; only changes made from the Loadouts screen are saved to the loadout. You can create up to 12 different loadouts.

Teams!
From the game lobby, you can choose to play the game in either 'Solo' mode or 'Teams' mode. Solo is the existing 'free for all' mode where everyone competes for themselves, as is Pummel Party tradition. Teams is a new mode where you work together with up to three other players, and all game progress is shared between the players on each team. The supported team sizes are: 2v2, 3v3, 4v4, 2v2v2, and 2v2v2v2.
- When playing in teams mode, all goblets, keys and items collected are shared between members of the same team.
- All minigames have been updated to support team mode. This includes combined points scoring, a new UI to show each team's score, and an updated results screen.
- With teams mode, the Pummel Awards are decided per team rather than per player. The Minigame-Only game mode also groups players as teams when awarding points.
- Friendly fire against teammates is disabled by default (so you can't ride a rocket into your teammates, or kill them in Barn Brawl for instance) but this can be changed through a new general ruleset option if you'd like things to be a bit more chaotic.

Minigames
Two new official minigames join the roster, Forklift Fling and Risky Rubberbands. Several of the existing minigames have also been updated based on your feedback.

New Minigame: Forklift Fling
- Drive your forklift around a warehouse and fling pallets of goods into your basket to earn points. Watch out though, as other players can fling you into the air too! The player with the most points when time's up wins.

New Minigame: Risky Rubberbands
- In this skill/timing-based minigame, the goal is to be the first to make your watermelon explode by wrapping it in rubber bands! Release the rubber bands as close to the center of your watermelon as you can to earn more points. Earn enough points and your melon will explode, leaving you victorious (and covered in melon juice).

Minigame Updates

Animal Arithmetic
- Other combinations of animals riding other animals will appear to distract you from the one

### 2024-02-07  Version 1.13.4f
1.13.4f
Added
- Added a button to clone a ruleset, creating a new ruleset with the same settings.
- (Mod Editor) Actions within the Logic Component's "Hit" and "Weapon Hit" triggers can now target the 'Activator'. That's the object that hit or shot the logic trigger.
- (Mod Editor) Added support for importing .mp3 and .ogg audio files for use in mods.

Changed
- The Default ruleset can no longer be directly edited.
- Updated the appearance of the ruleset menu slightly.
- Rulesets are now sorted alphabetically (excluding the Default ruleset, which is always first).
- Board Modifier descriptions are now shown at the top of the ruleset menu when hovering over their ruleset option.

Fixed
- (Mod Editor) Fixed the 'Damage Player' action not removing a player's Cactus if "Drop Keys" wasn't enabled.
- (Mod Editor) Fixed an instance of a bug causing keyboard input to stop working sometimes after deleting objects.
- (Mod Editor) Fixed the 'Set Placement' action not working on any rounds after the first in multi-round minigames.

The previous patch, 1.13.4e, didn't have patch notes but fixed an issue with rulesets that caused some players to become stuck in the mid-game pummel awards, or become unable to roll the dice on their first turn. Please let us know if you are still experiencing either of these issues.
Thank you to everyone for playing, reporting bugs and offering feedback and suggestions!

### 2024-01-01  1.13.4d
1.13.4d
Changed
- Random Pummel Awards challenges are now far more likely to be unique, rather than being a duplicate of another challenge.
- When bots use the Arcade Challenge item, they will now target the player with the lowest number of trophies/goblets.
- The joysticks and buttons of the Arcade Challange item now match the colors of the players using it.
- Updated the Arcade Challenge item's "Paddles" minigame:
- The ball now reaches a higher maximum speed.
- The possible angles that the ball can bounce at when hit have been adjusted to give more precise control.

Fixed
- Fixed a game softlock after the mid-game Pummel Awards ceremony if you had no minigames in the ruleset.
- Fixed rulesets occasionally failing to be deleted, causing them to reappear when the game is restarted.
- Fixed broken localizations for the "You Escaped!", "You were caught!" and "Try Again!" text in Pummel Prison and Foggy Fall.
- Fixed player nametags not disappearing in Spooky Spikes when players fell off the stage.
- Reduced the size of player nametags on Word Wars.

### 2023-12-21  1.13.4c
Fixed
- Fixed the General ruleset options not updating correctly when changed in online lobbies.
- Fixed adding/removing Pummel Award Challenges not updating correctly in online lobbies.
- Stopped the mid-game pummel awards from removing players' equipped cactus suits.
- Stopped the News button from overlapping with other UI.
- You can once again play bot-only games.
- Minor visual fixes for some minigames.

### 2023-12-17  Update 1.13.4
1.13.4
This patch brings several new ruleset options to the game, many of which have been suggested by the community. It also includes general improvements and bug fixes across the game and mod editor.
Added
New Ruleset Options
- Added random Pummel Award challenges to the ruleset!
- When creating challenges, you can have the game choose the Pummel Award criteria randomly between the available options each time you play.
- Per challenge, the game can choose randomly between Most/Least, any of the 6 statistics, and Mid/End-game Pummel Awards.
- If randomising the award statistic, you can choose which of the six can be randomly selected. This is useful if you only want the game to randomly pick between three of the six statistics for example.
- Not everything has to be random; you can choose to only randomise part of the challenge. E.g. You can randomise 'Most'/'Least' but keep it fixed to 'Minigames Won'.
- Added the ability to play any map with a custom number of trophy chests.
- Play with up to 8 trophy chests at once!
- This can be found in the General section while editing a ruleset.
- You can now choose the number of keys needed to open the trophy chest, along with how many keys players will begin the game with.
- Choose from a set of values ranging from 0 to 150 keys.
- These options can be found in the General section while editing a ruleset.
- Added a new board modifier: 'Randomize Chest Cost'.
- Every time a chest is placed on the board it will have a random cost to open. This cost will vary between 5 and 80 keys.
- When used in conjunction with the 'Fake Chests' modifier, all three chests will have the same cost, but the cost will change each time the correct chest is collected and the chests are shuffled.

General
- Added text above trophy chests on the board to show how many keys are required to open them.
- Added player nametags.
- Helps to identify players in-game.
- Names show up above players and/or below the score UI in minigames depending on the current mode and minigame.
- Nametags can be disabled from the options menu.
- Added a news section to the main menu.
- Patch notes and other information will appear here.

Mod Editor
Minigame Mods
- Added 'On Round End' player event trigger.
- Players can now run a set of actions at the end of every minigame round.
- Added 'Round Start' and 'Round End' event triggers to the Logic component when used in minigame mods.
- This allows any logic components to run a set of actions on round start/end.
- The actions will only run if the logic component is enabled. One possible use for this is to enable a different logic component on each round, allowing for different things to happen based on which round it is.
- Added player nametag settings for minigame mods.
- When making a minigame mod you can choose between three nametag types:
- Screen Space: Nametags that remain at a constant size on-screen and are always visible.
- World Space: Nametags that use a size based on distance but are always visible.
- True World Space: Nametags that use a size based on distance and can be hidden behind objects in the world.
- The default value is 'True World Space' and this will be used with all existing mods. Minigame mod creators, feel free to update your mods to use one of the other nametag types if it suits the minigame better via 'Minigame Settings > Player Settings > Name Tags'.

Board Mods
- Added the 'Stop Rocket from entering' option on the Board Space component.
- This option will force pla

### 2023-09-13  Patch 1.13.2
This update improves the experience of loading into a game, among other improvements and fixes.

Added
- Added a new loading screen with progress indicators when loading into a game.
- Displays the current loading step to give a better idea of what is being loaded.
- The game no longer freezes for a long time while loading into a game.
- Added visuals and sound for falling into the water on Slippery Sprint.

Changed
- Improved game loading logic to improve loading times for online games.
- Improved mod loading times when entering a game.
- Improved resolution settings
- The resolution setting has been separated from the refresh rate.
- A separate Refresh Rate option has been included.
- Display options only appear when they are valid. For example, "Max Frame Rate" no longer appears while vSync is enabled, as those options cannot be used at the same time.

Fixed
- Fixed an issue that caused non-host players to occasionally load more minigame mods than needed when entering a game.
- Non-host players now correctly see how many players have finished loading when entering a game.
- Fixed an issue when trying to import broken .obj files in the mod editor.
- Fixed players who tie for a minigame placement not being shuffled correctly.
- Fixed a crash when creating prefabs or materials in the mod editor in some circumstances.
- Fixed board mods failing to open in the mod editor in some circumstances.
- Fixed overlapping UI header text in some aspect ratios and languages.
- Fixed the displayed controller input for 'Accelerate' in Rusty Racers.

Removed
- Resolutions that result in the UI being cut off on the left and right sides are no longer supported and will not show as available resolutions ingame.
- This includes all resolutions with an aspect ratio taller than 4:3.
- If your resolution was affected by this, it will be reset with this update.
- If you play on a vertical monitor where none of the previously available resolution options are supported anymore, a new set of 4:3 and 16:9 resolutions will be available that fit the monitor's width.

### 2023-08-31  Patch 1.13.1b
- Fix loading screen animation when second game is loaded.
- Fix 'Magma Mages' controls.

### 2023-08-30  Patch 1.13.1
- Fixed crash on Steam Deck when loading minigames.
- Fixed incorrect controller button icons on Steam Deck.
- Fixed a crash with the rocket skewer item in some situations.
- Minor UI changes to the loading screen.

### 2023-08-28  Update 1.13
1.13.0
This update introduces some frequently requested features to the mod editor that will allow creators to make more exciting and unique custom boards.

It also brings a refresh to most of the game's user interface, improving the use of space to allow text and other items to be larger and more readable for those playing on small screens or with others sitting far from their monitor/TV.

Finally, bug fixes and other minor features/changes have been included based on player feedback.

Board Mod Feature Update
Added
- Added a new trigger to the Board Space Event Component, the 'On Player Pass' trigger.
- This trigger runs a set of actions as the player passes over the board space. The player doesn't need to end their turn on the board space for the actions to run.
- Board space connections can be enabled/disabled while the board is being played.
- You can disable a connection in the editor using the inspector.
- You can enable/disable/toggle a connection at playtime using the new 'Set Connection Active' action.
- New action: Display Popup
- Displays a custom popup, similar to the one when you reach a trophy chest or land on a recruit space.
- You can set the speaker name, speaker image, popup text and buttons that will be displayed on the popup.
- You can use up to four custom choice buttons, in addition to a general "close" button (which you can also set your custom text for) that will simply close the popup.
- Buttons can be set to require a payment to be pressed, similar to how the popup for the chest requires 40 keys to open the chest.
- You can make the player spend keys, health, trophies or an item per popup choice. Choices can also have no cost.
- Buttons can run a set of actions when pressed. They can even trigger other 'Display Popup' actions, allowing multiple popups to be chained!
- New action: Set Connection Active
- Allows connections between board spaces to be enabled/disabled/toggled.
- If all outgoing connections from a board space are disabled, one will be enabled at random to avoid creating a dead-end.
- New action: Set Board Space Active
- Board spaces can be Enabled/Disabled/Toggled at runtime.
- When a board space is disabled, it will act like a pathing space; players will freely walk through where it was and the space itself will be invisible.
- The Logic component is now supported in board mods.
- This allows creators to perform basic actions such as moving, enabling/disabling and destroying objects and spawning prefabs in boards.
- Note : It doesn't have access to any actions that affect the gameboard as these can only be used from custom space events (On Player Land, On Player Pass).
- Added a new board connection type: Jumping
- The player will visibly jump between the two spaces. Use this to make the player jump to distant or elevated board spaces where it doesn't make sense to make the player walk.
- If riding a rocket, the rocket will fly between the two spaces.
- The Bunny from the Dark Summoning Staff can also jump between spaces connected by the Jump connection type.
- Added buttons in the mod editor on each component and action to quickly open the corresponding wiki page.
- Added a new board preset to the mod editor that can be selected when creating a new mod. It is called “Advanced Board” and includes examples of how to build some advanced features in boards including:
- An item shop.
- An elevator.
- A path that costs keys to take.
- A pair of paths that swap which is available each time a player tak

### 2023-04-23  1.12.1n
1.12.1n
Improved reliability of mods in online games.

### 2023-04-06  Version 1.12.1m
1.12.1m
Added
- Added a warning for the host of an online lobby if they try to play a board mod with 'Private/Hidden' or 'Friend-only' visibility on the workshop.

Changed
- The reaper no longer steals keys from players wearing a cactus. The cactus now protects against the attack and is removed as usual.
- Players who achieve 3rd place after a minigame are now always rewarded an item.
- Removed some spooky audio that would occasionally play on some boards...

Fixed
- Fixed an issue where players in online lobbies would never finish downloading minigame mods, leading to an endlessly spinning Steam icon beside their name and the lobby host not being able to start the game.
- This usually happened when there were some private/friend-only minigame mods in the ruleset. Now, any minigame mods that failed to be downloaded by clients are automatically disabled from the ruleset to allow the game to begin.
- Trying to play a private/friend-only board mod can still result in the endless loading icon for players that aren't able to download the board, but the new warning should alert the lobby host to this so they know to change the board mod.
- Fixed a bug where the minigame results screen would get stuck if there were no minigame mods in the active ruleset.
- Fixed players not being able to roll the dice if they were killed at the start of a round in a board (e.g. from a board event or the toxic barrel damage).
- Fixed player names in lobbies occasionally using an older name, rather than the user's current Steam name.
- Fixed non-host players occasionally not seeing the correct preview image in the lobby when switching game modes.

### 2023-03-26  1.12.1L
1.12.1l
This patch focuses on game stability, performance and mod networking consistency.
Added
- Added an option to the Spawn Prefab action that allows the spawned prefab to be parented to the target.
- This sets the prefab instance's parent to the transform of the target so the prefab will move with the target.
- Added the ability to provide the Spawn Prefab action with a position and rotation offset when spawning prefabs at targets.
- If the prefab is parented to the target, these offsets are in local space, otherwise, they're in world space.

Changed
- Greatly improved game performance when loading mods in the background at the start of a game.
- Mods now load faster in the background and have a reduced impact on the framerate.
- Improved load time when playtesting mods in the mod editor while many mods are installed.
- Improved load time when starting a game when many minigame mods are installed but are not all used in the current ruleset.
- Changes to melee attacks with custom player visuals:
- Melee attacks (punching, using melee weapon items) will now hit other players' custom visuals in workshop minigames (rather than just their solid collider).
- The area of effect of a melee attack's swing now adjusts its position based on the player's collider size when they have a custom player visual set.
- These changes should make melee attacks more reliable and likely to hit if using custom player visuals.
- Player jumping is now more forgiving when you hit jump just before landing. This will now cause you to jump as you land instead of ignoring your input.
- Updated some text on the online Join Lobby Screen

Fixed
Stability
- Fixed occasional crashes/freezes when entering/exiting the mod editor while loading mods in the background.
- Fixed non-host players not installing any mods that were loaded in the background on the lobby host after the client joined the lobby. Now the client will correctly install the mods as the host loads them.
- Fixed a desync in the available minigame mods in a ruleset if the host loaded mods after a game had started.
- Fixed issue where some actions in mods would occasionally not work as expected when playing the mod multiple times in the same session.
- Improved memory usage
- Reduced memory usage of mods loaded in the background at the start of a game.
- Fixed some assets staying in memory when leaving the mod editor.
- Fixed some assets from modded minigames/boards staying in memory when finishing a game.
- Fixed a memory leak when browsing the in-game workshop browser.
- Fixed some action references in workshop boards not loading after the first game when playing multiple games on the same board in the same session.
- This just means custom board spaces should work as expected when replaying the same workshop board.

Networking
- Networking improvements to prefab spawning, minigame item giving/dropping and setting player visuals.
- Fixed non-host players occasionally not picking up items and desyncing from the host player if they're spawned on top of an item in a minigame.
- Fixed the Stun Player action not always respecting the action order. Now it will stun players at the correct time.
- Fixed very short stun durations permanently stunning non-host players with poor connections when playing online when using the Stun Player action.

QOL
- Fixed Advanced target references in actions within prefabs being corrupted when duplicating the prefab. Now when duplicating a prefab, the action targets within the n

### 2022-12-08  Workshop Support Update
Update 1.12.1 Workshop Support! New Minigames! New Board Map and more in the latest and biggest update to Pummel Party yet! Check out the details below.

Workshop Support Pummel Party now supports both minigame and board mods through the steam workshop.
Players will be able to create these mods using the inbuilt Mod Editor and upload them to the steam workshop where other players will be able to install and download them using the Workshop Browser.

Mod Editor Beta So how do you create mods? With this latest update Pummel Party now includes an inbuilt mod editor. Which facilitates the entire process of creating and publishing a workshop mod.

Minigame Mods Choose from six different minigame templates for bringing your own minigame ideas to life!
- Minimal Third Person
- Minimal Top Down
- Simple Arena
- Third Person Obstacle Course
- Third Person Shooter
- Top Down Shooter

Board Mods With the included features users will be able to quickly and easily create new board maps.

Custom Board Spaces Create custom board spaces and interactions using the Action Editor.

Action Editor The action editor provides an easy way to create custom logic for both minigames and custom board nodes. Actions are triggered by events in minigames and when a player lands on a custom space on a custom board map, actions are executed sequentially and handle necessary networking logic. Different actions are available in boards and minigames.

Importing The pummel party mod editor supports importing and display of custom sounds, models and images.
- Images (*.png, *.jpg)
- Sound (*.wav)
- Model (*.obj)
Custom materials can also be created using imported images.

Workshop Browser The workshop browser provides access to search, filter and subscribe to mods from the steam workshop inside pummel party.

Workshop Wiki The workshop wiki, available at https://workshop.pummelparty.com/ contains a wealth of information and tutorials that players will find useful to get started modding Pummel Party. We believes it's not only important to provide the tools but to also provide documentation on how to use those tools, we hope you'll find it useful!

New minigames Included with this update are four new minigames which have been created using the new Mod Editor.
This means you can also edit and use these minigames as templates for your own creations!
Aftershock Arena
Use a variety of weapons to fight to the death in this third person shooter. Player with the most kills wins.
Pummel Punch
Don't fall off or die otherwise you'll lose points. Player with the least deaths when the timer ends.
Foggy Fall
Navigate the obstacle course and be the first player to reach the end!
House Hunting
Using twin stick controls search the house for your enemies and dispatch them, be careful as you only have one life per round. Players revive between rounds.

Pummel Prison Board A new board map is available "Pummel Prison". As with the new minigames this board was also created using the mod editor.
- Prison Break! Escape the prison while trying not to get caught by the guards.

Misc
Minigames upgraded from four to eight players max Previously a number of minigames were only available to four or few players (Listed below). Now all minigames can be played with up to eight players.
- Animal Arithmetic
- Bouncing Balls
- Elemental Escalation
- Gift Grab
- Grifting Gifts
- Mortar Mayhem
- Rockin Rhythm
- Swift Shooters

We hope you enjoy this latest update and can't wait to see what everyone creates using

### 2021-04-15  Pummel Party Rivals update
Version 1.11.1 is the newest update for Pummel Party which includes a new map and cosmetics in collaboration with Twitch.tv

Twitch Rivals

A group of 8 creators will play 2 full games of Pummel Party for charity. Featuring a specific game community or group of creators that have good rapport to create a fun social experience.

Click here to check it out at 10:00am PDT April 16th.

New Map "Rival Arena"

Dive into the Rival Arena where the physical meets the digital. Ideal for 4-8 players.

New Hats

New Cape

Thanks for checking out our latest update and for your continued support of Pummel Party.
Don't forget to tune in for the Twitch Rivals event, see above for details.

### 2020-12-22  Pummel Party Winter Update
Version 1.10.1 is the latest update to Pummel Party bringing with it new fun minigames and cosmetics.

New Minigames
Bounding Blocks

Capture blocks by stepping on them! Other players can't step on your territory so maneuver around them to capture the largest area you can, the player with the most territory at the end wins.

Selfish Stride

Choose to be selfish or not, select a bridge discretely because if more than one player chooses the same bridge it will collapse and you get nothing.

Fractured Faces

Rearrange the puzzle back into its original form by moving and rotating each piece, the first player to finish wins.

Memory Menu

Memorize the displayed ingredients, once you have collected them all take them to the cooking pot to gain points.

Hats

Unfortunately we weren’t able to get translations done in time for this update but they’ll be coming soon in a patch.

It’s been more than 2 years since Pummel Party was first released, we’ve been excitedly putting out updates every 3-4 months since then, we did recently take a break to spend time with family and recharge which was especially needed during these difficult times.

We hope you enjoy the new content we’ve added with this update and we look forward to seeing you again when we release our next update, stay tuned!

### 2020-06-25  New Map, New Minigames, Workshop Teaser plus more
Update 1.9.1
Version 1.9.1 the newest update for Pummel party is here! Bringing exciting new content for everyone to enjoy. Find out all the details on this and future updates in the post below.

Overgrowth Map
Explore the overgrown ruins of this ancient temple in our newest map "Overgrowth". This map also includes a new chest mechanic that presents three chests in a shell type game where the player has to follow the chest containing the goblet as they are shuffled around. Once opened chests not containing the goblet will disappear in a puff of smoke. This mechanic can also be enabled on other maps or disabled entirely using the modifier system detailed further below.

New Minigames Rolly Ragdolls
Roll your way to victory by navigating past the many obstacles in your way, but don't fall too far behind or you will end up dead. The player who makes it the furthest wins.
Billiard Battle
Shoot yourself around the table knocking the other balls into the pockets while whacking the other players out of your way. The player who sinks the most balls wins.

Modifiers
Not to be taken too seriously but we've added a bunch of modifiers to spice up multiple games of Pummel Party. Described below is what we've added with the latest update, we're still looking to add more, if you have any modifiers you would like to see in Pummel Party let us know on the forums!

Name Description Double Time! Makes the board game mode twice as fast. Unlimited Items Provides unlimited items to all players after the first turn. One Hit Kill Causes all damage sources to kill in one hit. Fake Chests Fake chests not containing a goal will be spawned. Blood Bath Increases the amount of blood spawned when players are damaged. Big Head Increases the size of players heads. Pinata Causes all keys to be dropped whenever a player is damaged.

Workshop Teaser We've heard from many people that they'd love to be able to use the steam workshop with Pummel Party, although the game was not at all originally designed to support the steam workshop we've decided that the ability for everyone to make custom boards, maps, items and minigames would be really cool!

To that end we've started working on integrating a custom map editor in to Pummel Party, we wanted to give you a quick sneak peek at what we've made so far but there's still a lot of work to go on the Pummel Party editor and a lot of decisions we need to make to balance how powerful the tools are versus how user friendly they are. We're hoping to have workshop support added by the end of this year and we're really looking forward to seeing all the cool things our players will make with the tools that we're working on!

We hope you enjoy our latest update and look forward to what we have in store for the rest of the year, thank you for all your positive comments and support, we really appreciate it. We'll see you all again when we release our next update!

Pummel Party Patch Notes 1.9.1
General
- Added minigame 'Rolly Ragdolls'.
- Added minigame 'Billiard Battle'.
- Added map 'Overgrowth'.
- Added board modifier 'Double Time!'.
- Added board modifier 'Unlimited Items'.
- Added board modifier 'One Hit Kill'.
- Added board modifier 'Fake Chests'.
- Added board modifier 'Blood Bath'.
- Added board modifier 'Big Head'.
- Added board modifier 'Pinata'.
- Added an option in the general rulesets to have control the maximum and minimum dice roll.
- Fixed a bug where you couldn't directly type into the name edit window.
- Fixed missing trans

### 2020-03-26  New Items, Translations, Minigames, Cosmetics and more
Update 1.8.1
Hey everyone! Lets dive into the latest update for Pummel Party version 1.8.1.
This update includes exciting new content, fixes and improvements check out the details below.

Weapons Cache
With this update we have added a new interactive board element called the "Weapons Cache Space" this space gives the first player to reach it one of the four new powerful items described below, the space then despawns for three turns before respawning.

Icon
Name
Description
Nuclear Waste Barrel
Pour nuclear waste on another player bloating their hands and head preventing them from using items and damaging them for multiple turns.

Arcade Challenge
Challenge another player to a retro game using this arcade machine, the winner gains a goblet.

Giga Laser
Atomize any player anywhere on the map with this item killing them in one shot.

Dark Summoning Staff
Summon an ancient evil that patrols the map killing your enemies.

You can also control the respawn rate and if this space or specific items are enabled in the ruleset options.
Translations
Pummel Party has now been fully translated in to the following 9 languages.
- Français (French)
- Italiano (Italian)
- Deutsch (German)
- Español - España (Spanish - Spain)
- Русский (Russian)
- 简体中文 (Simplified Chinese)
- 繁體中文 (Traditional Chinese)
- 日本語 (Japanese)
- 한국어 (Korean)
New Minigames

Two new minigames have been added with this update. Both of which will test your reaction speed!
- Batty Batters - Hit the falling objects with precise timing to gain points.
- Pack and Pile - Use precise timing to place your boxes in a pile, first player to the top wins.

New Hats
- Pigtails
- Irish
- Shark
- Squid

New Unlockable Capes
- Cosmic Cape
- Forest Cape
- Wireframe Cape
- Water Cape

Console Ports Announcement

We've heard from many of you that you want to play Pummel Party on console so we've begun working on bringing the game to Xbox One and PS4 without impacting the pace of updates for the Steam version which is still our main priority. We don't have any solid date for when you can expect the release but we will keep you updated on our progress.

We hope you have fun with the new update and want to thank you for all your kind comments and support, we really appreciate it. We'll see you all again when we release our next update!

Pummel Party Patch Notes 1.8.1
General
- Added difficulty curve to breaking blocks minigame
- Made present item minigame selection consider played minigames
- Performance Optimization for Main Menu, Board Maps, and various minigames
- Improved load time for Daring Dogfight and Rotor Race
- Implemented steam cloud saves for rulesets, saves and unlocks
- Added a maximum frame rate control in graphic options
Cosmetics
- Added 'Cosmic' cape
- Added 'Wireframe' cape
- Added 'Forest' cape
- Added 'Water' cape
- Added 'Pigtails' hat
- Added 'Irish' hat
- Added 'Shark' hat
- Added 'Squid' hat
Visual
- Added present item despawn animation
- Added a fade transition when disconnecting
- Improved select color in load/save menu
- Improved minigame transition smoothness
- Reduced camera shake in Temporal Trails
- Added respawn animation to explosive barrel on pirate map
- Added scorch mark decal to explosive barrel on pirate map
- Added pre-explosion animation to explosive barrel on pirate map
- Added scorch mark decal to eggplant explosion
Bug Fixes
- Fixed a bug which allowed players to skip a portion of the Rotor Race minigame
- Fixed a bug which caused low fps in the options menu
- 

### 2019-12-19  Pummel Awards, Minigames, Rulesets, Game Statistics & More
Update 1.7.1
Hey everyone! We're back again with another update for Pummel Party.
Todays update brings us to version 1.7.1 and includes both feature and content updates.

Pummel Awards
With this update we've added a new feature called 'The Pummel Awards' this is an update to the core board game mode that makes the last few turns of a game more interesting. Throughout the game we track certain statistics and then at the end of the game we give out goblets to the players that have achieved certain challenges.

By default the Pummel Award challenges are as follows:
- Player with the most damage dealt at the end of the game.
- Player with the most keys gained at the end of the game.
- Player with the most minigames won at the end of the game.
These challenges are completely customisable, you can set them up to track different statistics, to be given out at the middle of the game or at the end or just completely disable them it's up to you!

New Minigames

We've added two new minigames with this update which include the following.
- Motor Murder . - Show your driving ability and gather powerups to aid you in destroying your enemies.
- Sharky Swim - Try to escape or play as the shark and kill the real players before they get away!
Rulesets
With the addition of the Pummel Awards the options for the game are becoming more complex along with this and our plans to provide more options in the future we've decided to add a new way to manage and control your game options using rulesets. With the new ruleset system you can create and manage multiple different rulesets controlling things such as active minigames, items and how the Pummel Awards are given out. In addition these options are now networked from the host to the clients so you can see what options a host has set in the lobby.

Post Game Statistics
We've added a new statistics screen that you can view at the end of the game so that you can get a better idea about how the game went. Right now we track the above statistics (let us know what statistics you think we should add in the future!)

New Hats
- Elf Hat
- Unicorn Hat
- Cupcake Hat
- Ice Cream Hat
New Unlockable Capes
With this update we've added a new type of cosmetic for you to show off your style! These new special capes can be unlocked from the 'Unlock' menu on the main screen using the goblets you've earned in game. We'll be continuing to add new capes in future updates so let us know what kind of special cape you think would be cool!
- Golden Cape
- Rainbow Cape
- Fire Cape
- Money Cape
This will be us signing off for 2019 but we're excited to see where we can take Pummel Party in 2020. Thankyou all for your support and kind comments! We'll see you again when we release our next update.

We've just pushed an update (1.7.1f) with a fix to the issue with the new Motor Murder minigame.

Pummel Party Patch Notes 1.7.1 General
- Added Pummel Awards
- Added Rulesets
- Added post game statistics to end game screen
- Added minigame Sharky Swim
- Added minigame Motor Murder
- Added Unlock menu
Cosmetics
- Added 4 new hats
- Added 4 new capes
Improvements
- Improvements to Aerial Attack minigame
Bug Fixes
- Fixed a bug that prevented multiple game saves in the same session
- Fixed a bug where gaining keys while moving towards the chest would not count towards paying to open the chest
- Fixed a bug where gaining keys just before game end would not be counted
- Fixed a bug that showed arrows keys instead of analog sticks for movement controls


### 2019-09-19  8 Players & Random Board Map Update
Update 1.6.1
Hey everybody, we're back again to bring you another update for Pummel Party.
Todays update brings us to version 1.6.1 and includes both feature and content updates.

Maximum Players Increased to 8

A major feature of todays update now allows you to play with up to 8 players online and locally, so that extra friend that may not have been able to play previously can now join in on the friendship ruining fun! Please note: Currently 30 of the 38 minigames work with more than 4 players, in future updates we will fix some of these but unfortunately not all minigames will work with 8 players due to their fundamental designs.

A note on 8 Local Players:-
In order to play with 8 local players using 8 XInput controllers you will need to go in to the options and disable the option 'Use XInput'. By default we use XInput for XInput compatible controllers however XInput does not support more than 4 controllers.

Minimum Players Reduced to 2
We've removed the requirement for 4 players to be in the game before it can be started, this means if you just want to play with 2 or 3 players you will no longer have to add bots to your game.

New Randomized Board Map 'The Rift'

We've added a new board map with todays update. This map is unique in that it randomly selects a layout and then procedurally selects the spaces that are used within that layout. This means that each time you play this map will be a unique experience. Along with this the map contains a unique board event which reverses the direction of the map during play which will certainly cause some frustrating but funny moments!

Alternate Minigame Maps

We've laid the groundwork to allow us to randomly select alternate maps for minigames and in todays update we've added an alternate map for the 'Explosive Exchange' minigame. We'd love to hear from you what minigames you think would most benefit from having alternate maps, let us know in the comments!

A Year of Pummel Party
It's now been one year since we first launched Pummel Party, It's been a wild and awesome ride. We really appreciate all your support and kind comments. But just because we've been out for a year doesn't mean we're done yet, so we hope you'll have fun with this update and look forward to our next one! Thankyou.

Pummel Party Patch Notes 1.6.1
General
- Increased maximum players from 4 to 8
- Decreased minimum players from 4 to 2
- Added new randomised board game map 'The Rift'
- Added support for alternative maps and added an alternate map for 'Explosive Exchange'

Bugs
- Fixed a lighting bug in WinterMaze
- Increased the animation speed of the "Swap Portal" item when swapping
- Fixed a bug where AI will fail to reach target with "Swap Portal" item
- Fixed a bug in "Rusty Racers" minigame where outline would remain after cart was destroyed
- Smoothed out movement between icebergs and other parts of "Winterglow" map
- Fixed a bug where the winner is calculated before all keys have been collected

### 2019-06-25  Update 1.5.1
Update 1.5.1
Hey everyone!

Just a quick update today adding two new minigames and fixing a few things.

Pummel Party Patch Notes v1.5.1

General
- Added minigame Miniature Motors
- Added minigame Rockin Rhythm
- Added more sequences to Laser Leap minigame to prevent players from just standing in center

Bugs
- Fixed bug which caused Rotor Race to incorrectly select winner

We'll see you all again when we release our next update where we are aiming to include a new map and new items. We hope you have fun and thank you for all your support, we really appreciate it.

### 2019-05-17  Update 1.4.1
Update 1.4.1
Hi everybody!

We're here again with another update adding an additional four new minigames, improving performance and fixing bugs along with many other things.

New Minigames

We've added four new minigames with this update which include the following.
- Rotor Race
- Cannon Circle
- Daring Dogfight
- Sidestep Slope

Pummel Party Patch Notes v1.4.1
Here are the full patch notes for this update

General
- Added minigame Sidestep Slope
- Added minigame Cannon Circle
- Added minigame Rotor Race
- Added minigame Daring Dogfight
- Added maximum time limit per round to Snowy Spin
- Added a laser aimer to Shotgun item

Performance
- Improved fps by 200-300% depending on minigame/board
- Reduced initial load times by 3-4x
- Reduced ram usage from around 800mb to 300mb

Cosmetic
- Added 6 new colors (Orange, Purple, Pink, Light Blue, White, Gray)

UI
- Stopped UI timer element from going in to negative numbers.
- Attempted to fix issue which caused the minigame scene to dissapear before the result screen UI was shown
- Made the minigame preview video show a screenshot if the video fails to load
- Fixed desaturation effect on death in the 'Barn Brawl' minigame
- Fixed text alignment in lobby options
- Fixed alignment of kick button
- Fixed Rusty Racers UI sometimes showing players ahead of their current position
- Improved transition from minigame score screen to board
- Removed unecessary timer from Mortar Mayhem

Bugs
- Fixed issue when players tied in a minigame the player in the first controller slot would always go first
- Fixed issue when rolling turn order, if players rolled the same the player in the lower controller slot would always go first
- Fixed players sometimes falling infinitely through the ground in the 'Acidic Atoll' minigame
- Fixed bug where killer on halloween map would hit players when he shouldn't be able to
- Attempt to fix bug where players in the 'Snowy Spin' minigame would spawn in strange locations between rounds
- Attempt to fix issue where portal effects linger when ping is high
- Fixed Bullet Barrage achievement requiring you to live for 70 seconds rather than the stated 50 seconds
- Fixed incorrect map extents on Winterglow Map
- Fixed AI not being able to use Eggplant correctly in maze
- Disabled Mortar Mayhem camera being enabled on pre-game
- Disabled Breaking Blocks camera being enabled on pre-game
- Fixed a hole in the Crown Capture minigame
- Attempt to fix falling through the ground in Magma Mages
- Fixed a bug that might cause minigames to not end properly in rare cases
- Fixed Beehive audio not being influenced by global volume controls

Thanks for all your support, we'll see you again when we release our next update!

Edit: We have pushed out an update fixing some issues, adding new controls for the planes and exposing the plane controls in the options menu for rebinding if you'd like to use something different.

### 2019-04-02  Networking Update
Hi all,

We're releasing a patch today to improve the reliability of connections being established between players.This issue mostly appears as a "No Response From Host" error for some users.

What we've done
We've integrated steam networking in to the game as a backup connection method. The game will first attempt to connect normally without using Steam but if a connection cannot be established it will fallback to Steam. The Steam networking implementation has a more robust connection method and also if no direct connection can be established it will route the connection through one of Steams relay servers.

Basically what all of this means is that connections should be established much more reliably now. Please let us know if you experience any issues with this change or if it has improved anything for you.

Thanks,
Rebuilt Games

### 2019-03-22  More New Minigames - Update 4
Hi everyone,

Just a quick update today adding four new minigames bringing us to version 1.3.1 of Pummel Party.

New Minigames
- Swift Shooters
- Animal Arithmetic
- Traffic Theft
- Word Wars

Have fun!
Rebuilt Games

### 2019-03-01  New Minigames! - Update 3
Hi everyone!

We hope you've been having fun playing Pummel Party, we're here today to let you know about our latest update and our current plans for the year.

Update 1.3.0 and 1.3.1
This update brings us to version 1.3.0 of Pummel Party and is the first part of a two part update the second part of which we will be releasing in approximately two weeks. Todays update contains the first batch of four new minigames including the following.

Laser Leap
Jump over lasers at your feet, try to last as long as you can as the lasers become faster and more complicated!

Mortar Mayhem
Memorise the arrows shown each round and move in sequence to dodge the mortar explosions the last player alive wins.

Crown Capture
Hold the crown to gain points, knockout other players to take the crown and stop them from taking it.

Mystery Maze
Memorise the route before it dissapears! be the first to the goal to win, but make sure not fall in to the void below your feet!

Along with this the update also includes a number of fixes to various issues.
Update 1.3.1 will be the second part of update 3 and will contain the second batch of four new minigames.

So What's Next?!
We want to give you a decent idea of our current plans and an overview of our planned update timeline so that you know what we're up to and what to look out for.

Update 1.3.1 - (Approximately 2 weeks)
This update which will be releasing reasonably soon will contain a second batch of four new minigames.

Update 1.4 Foundation Update - (6-8 weeks after 1.3.1)
This update will be about improving the core of Pummel Party things such as translations, performance improvements, customization upgrades and gameplay tweaks/additions such as post game rewards.

Update 1.5 Content Update - (6-8 weeks after 1.4)
This update will be very similiar to previous updates before and will add to the content of the game with a new map and new minigames.

So that's our plans for the near term and what we're currently focused on while we continue to improve Pummel Party.

Thanks for all your support!
Rebuilt Games

### 2019-02-04  Upcoming Update & Future Plans
Hi All!

We hope you had a great time over the holiday season and have been enjoying the winter update.
In this announcement today we wanted to give you a quick update on what to expect in the coming months and weeks for Pummel Party.

The Next Update
We've been working on a bunch of new minigames for our next update and we're hoping to release that to you in the next few weeks, stay tuned!

Content Update & Housekeeping Update
After we release the above minigame update we currently have plans for two updates.

The Content Update will be similar to our two previous updates adding new minigames and maps.
The Housekeeping Update will include translations, performance improvements, customization upgrades and gameplay tweaks/additions such as post game rewards.

Future Plans
Of course while what we've mentioned above is our short term goals for Pummel Party we don't consider the above to be the end of the line, we're sure there are many more ways that we can improve Pummel Party and make it the best that it can be! So what would you like to see in our future plans? Please let us know in the comments!

Thank you for your support and positive feedback, we hope you look forward to our upcoming updates to Pummel Party!

### 2018-12-20  Winter update has arrived!
New map 'Winterglow'
For this update we've added an entirely new winter themed map to fit with the season. The new map also has a unique maze area that changes during the game.

New present Item
We've added a new 'Present' item to the game open it up to find out what's inside, have you been good or bad?!

New Achievements
We've added 21 entirely new achievements covering all current and new minigames that will give you even more reason to do your best in every minigame!

New Hats
We've also added 5 new winter themed hats!
- Santa Hat
- Balaclava
- Beanie 1
- Beanie 2
- Snow Bike Helmet

Six New Minigames
This update includes the following new minigames
- Bouncing Balls
- Grifting Gifts
- Slippery Sprint
- Gift Grab
- Morphing Maze
- Breaking Blocks

Thanks to everyone who's played the game we really appreciate your positive feedback! We want you to know that we are still committed to making Pummel Party the best it can be. We hope you enjoy this new update and look forward to our next one!

### 2018-12-08  Upcoming Winter Update!
We've been hard at work creating new content over the last few weeks so we wanted to give you all a small update on what to expect!

This update will be available in less than 2 weeks and will be winter themed to fit with the season, containing a new map more minigames than our last update and new items. Stay tuned to our social media over the next few weeks to get sneak peeks of the new content.

Thank you all for your support it has been motivating to hear all the positive feedback. We're excited to continue working to make Pummel Party the best that it can be and we hope that you'll enjoy our next update.

Thanks
Rebuilt Games

### 2018-10-30  Halloween Content Update!
Today we're happy to announce the release of our first content update for Pummel Party!

New Board Game Map
We've added an entirely new board map called Pummel Town which includes new board mechanics like multiple goals in the form of trapped souls and an evil killer AI whose goal is to stop you from reaching those souls that he has trapped.

New Minigames

We've added four new minigames with this update including:-
- Sorcerers Sprint
- Tunneling Tanks
- Spooky Spikes
- Speedy Sabers

What's Next!
Over the next few weeks we're going to be working on a quality of life update addressing issues raised by the community.This includes but is not necessarily limited to the following:-
- Replacing disconnected players with AI
- Adding the ability to choose minigames in the rotation
- Adding Ability to choose items available in the game
- Improving network connections for high security routers

The Next Content Update
Once we're done with the above update we're going to start working on our next content update in which we're going to be focusing on new items and minigames.

Thanks to everyone who has been playing and enjoying the game, we hope you like this update and look forward to future updates for Pummel Party!

### 2018-09-27  Patch 1.0.6 - Bot Jack's Lobotomy
We have great news today for those who fear the robot uprising! The reign of bot jack has ended with patch 1.0.6. Let us know on the forums how you feel about the balance of the AI we will continue to tweak it in upcoming patches.

General
- Added text explaining turn order to minigame loading screen.
- Added UI text at junctions to display how many steps the player has left (option to disable in future patch).
- Fixed minigame Only Mode players being overly bright at times.

AI
- Added three bot difficulties ("Easy", "Normal", "Hard") where hard is equal to the current bots.
- Improved AI in Barn Brawl at higher difficulties.
- Improved AI in Elemental Escalation at higher difficulties.
- Improved AI in Acidic Atoll.

Temporal Trails
- Added a subtle visual indication to display the edge of the map.

Altitude Attack
- Added vertical looping to prevent players camping top of map.

Snowy Spin
- Reduced the wait time between each round.

Barn Brawl
- Added additional spawn points to prevent spawn camping.

### 2018-09-20  Pummel Party Released! & Future Updates
Prepare to ruin your friendships online or in person because you can now play Pummel Party!

Grab a couple of friends or setup some AI and get ready to use the absurd array of items to stop your enemies from winning on the board, or show your skills in the unique and nostalgic collection of minigames.

The Future
Release is just the beginning! we're currently working on and planning a free content update for Pummel Party. We'd love to hear what you'd like to see so if you have something you'd like to see please head on over to the forums and let us know!

It has been gratifying to hear how excited people are about the game and we're glad to finally be able to have you play it!

Thanks
Rebuilt Games

### 2018-08-11  Pummel Party Release Date
We're happy to let everybody know that Pummel Party now has an exact release date which is September 20th.

We've been hard at work adding some new minigames and items over the last few weeks here's some stuff we've been sharing on social media.

Elemental Territory Capture Minigame

Rideable Rocket Skewer Item

Thanks to everyone who's shown their support so far, we really appreciate it!

If you'd like to keep up to date check us out on
Twitter
Instagram
