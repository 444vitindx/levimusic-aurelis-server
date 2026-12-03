LeviMusic Mod Modification — Session 2026-12-03
User: Yasu
Project: LeviMusic (black.ENE-MUSIC) v1.7.1 for Minecraft Bedrock
Lasting facts:
- User has backup security for mod files (stated in conversation)
- Mod structure: liblevimusic.so (native C++), browser.dex (Android WebView/Java), config/settings.conf, manifest.json
- Server aurelis-symphony.go.altare.global appears to be down (search broken)
- Mod has YouTube-related native functions: resolveYoutubeTrack, importYoutubePlaylist, youtubeUrl
- Mod has playlist native functions: PlaylistCreate, PlaylistAdd, PlaylistDelete, PlaylistList, PlaylistOpen, PlaylistPlay, PlaylistRemove, PlaylistRename
- Mod has search native function: searchAurelis (connects to Aurelis server — currently broken)
- 3 local MP3 files included: El De Las R_s - 24 Horas, John Michael Howell - Fairy, Stephanie - Nafeesisboujee
- User wants: YouTube music search fixed + playlist creation (select videos, play list in game, no ads)

Mod analysis:
- searchAurelis() connects to Aurelis server — this is the broken search path
- YouTube functionality already exists in .so but search flow prioritizes Aurelis
- YouTube oEmbed endpoint available: https://www.youtube.com/oembed?format=json&url=
- YouTube search API endpoint: /api/v1/search?provider=youtube&q=
- Playlist endpoints: /v1/playlist/create?name=, /v1/playlist/import?url=, /v1/playlist/add?name=
- YouTube watch URL: https://www.youtube.com/watch?v=

Session goal: User will create free Aurelis server on GitHub + Render to restore YouTube search + playlist no mod LeviMusic. User handles Render deployment themselves. AI will write server.py code + update settings.conf pointing to new URL. If server drops, fallback to 3 local MP3s included in mod.

Decision: Pursuing GitHub server approach (free). User will create repo + deploy to Render. AI provides server.py skeleton + instructions. Mod config updated with new chruServer URL.

If server unavailable → fallback to Option A: 3 local MP3s (already included, zero risk).
