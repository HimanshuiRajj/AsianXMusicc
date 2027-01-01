# AsianXMusic

Telegram group/channel video chat music bot.
MIT license, see LICENSE.

## Pehle ye taiyar karo
| Variable | Kahan se |
|---|---|
| `API_ID`, `API_HASH` | https://my.telegram.org |
| `BOT_TOKEN` | @BotFather |
| `MONGO_URL` | MongoDB Atlas (Network Access mein server ki IP allow karo) |
| `LOGGER_ID` | Ek group; bot ko admin banao, voice chat permission do |
| `OWNER_ID` | Tumhari numeric Telegram ID |
| `SESSION` | Alag assistant account ka Pyrogram string session |

Baaki optional variables `sample.env` mein hain.
**`.env`, cookies aur session string kabhi GitHub par mat daalo.**

## GitHub par upload
GitHub par ek **khali** repo banao (README add mat karna), phir is folder mein:
```bash
git init -b main
git add .
git status          # .env list mein NAHI hona chahiye
git commit -m "AsianXMusic"
git remote add origin https://github.com/USERNAME/AsianXMusic.git
git push -u origin main
```
Password ki jagah GitHub Personal Access Token lagta hai.

## VPS (Ubuntu/Debian), Docker se
```bash
sudo apt update && sudo apt install -y git
curl -fsSL https://get.docker.com | sudo sh
git clone https://github.com/USERNAME/AsianXMusic.git && cd AsianXMusic
cp sample.env .env && nano .env
sudo docker compose up -d --build
sudo docker compose logs -f        # logs
```
Update: `git pull && sudo docker compose up -d --build`

Docker ke bina: `bash setup` chalao, phir `tmux` ke andar `bash start`.

## Heroku (paid dyno chahiye)
```bash
git clone https://github.com/USERNAME/AsianXMusic.git && cd AsianXMusic
heroku login
heroku create APP_NAME --stack container
heroku config:set API_ID=... API_HASH=... BOT_TOKEN=... MONGO_URL="..." LOGGER_ID=... OWNER_ID=... SESSION="..."
git push heroku main
heroku ps:scale worker=1
heroku logs --tail
```
Ye worker dyno hai, `web` nahi.

## Railway
1. https://railway.com par **New Project > Deploy from GitHub repo** se apna repo chuno.
2. Service ke **Variables** tab mein upar wale variables daalo.
3. Deploy karo aur **Deploy Logs** dekho. Domain ya port ki zaroorat nahi.

## Dhyan rakhne wali baatein
- Ek `BOT_TOKEN`/`SESSION` ek hi jagah chalao, warna session revoke ho sakta hai.
- Heroku/Railway ka disk temporary hai: downloads aur `.env` mein kiye badlaav restart par ud jaate hain. Variables dashboard se badlo.
- `/update` sirf git clone wale bina-Docker setup par chalta hai; baaki jagah dobara deploy karo.
- YouTube block kare to `COOKIES_URL` set karo.

## Bina Docker manual run
Python 3.11+, FFmpeg, Deno chahiye:
```bash
pip install -r requirements.txt
python3 -m asian
```

## Naam aur look badalna
`.env` (ya Heroku/Railway Variables) mein `BOT_NAME`, `FONT_STYLE`, `BUTTON_COLORS`, `THEME_COLOR` set karo, phir restart.
Docker par `.env` badal kar `sudo docker compose up -d` chalao.

## Smart features
`/mood` (mood mix), `/sleep 30` (timer), `/doctor` (music kyun nahi chal raha).

## Commands
| Kaam | Commands |
|---|---|
| Play | /play /vplay /playforce /vplayforce /stream (flags: -f -v) |
| Control | /pause /resume /skip [n] /stop /seek /seekback /loop /shuffle /queue |
| Naye | /now /volume /mute /unmute /replay /remove /move /clearqueue /autoplay |
| Channel | /channelplay, phir /cplay /cvplay /cstream /cpause /cresume /cskip /cstop ... |
| Music | /song /video /lyrics /playlist /delplaylist /toptracks |
| Group | /settings /playmode /auth /unauth /authlist /reload /reboot /lang |
| Info | /start /help /ping /stats /sudolist |
| Sudo | /broadcast /gban /ungban /block /blacklist /blchats /maintenance /autoend /videomode /set_video_limit /authorize /logs /logger /ac /speedtest /restart |
| Owner | /addsudo /rmsudo /eval /sh /vars /getvar /setvar /delvar /usage /update |

Platforms: YouTube (search, link, playlist, live), Spotify, Apple Music, SoundCloud,
Telegram files, direct/m3u8 links, Resso (service band ho chuki hai).

## Naye managers

| Command | Kaun | Kaam |
|---|---|---|
| `/ui` | Owner | Bot naam, font, button rang, start animation, thumbnail, start GIF |
| `/logmanager` | Owner | Logger group mein kya jaye (boot, start, play, join/leave, status, commands) |
| `/groups` | Owner | Saare groups ka status |
| `/manage` | GC admin | Welcome, join/leave info, VC start/end, VC join/leave on/off |
| `/setwelcome` `/setleave` `/resetwelcome` | GC admin | Apna message: `{mention} {name} {id} {username} {chat} {count}` |
| `/autoplay` `/radio gaana` | GC | 50 gaano ki list, 35 se kam hote hi refill |
| `/id` `/info` `/ginfo` `/admins` | Sab | Utility |

- `.env` banane ke liye `sample.env` copy karo; owner, sudo, logger aur links pehle se bhare hain.
- Bot ko group mein **admin** banao, warna member join/leave updates nahi milte.
- VC join/leave info ke liye assistant account group mein hona chahiye (toggle on karte hi join karta hai).
- Autoplay tabhi bharta hai jab video chat mein assistant ke alawa koi sun raha ho.
