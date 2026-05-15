"""Seed data for BonuszVadász - Hungarian casino affiliate"""
import uuid
from datetime import datetime, timezone, timedelta

def _id(): return str(uuid.uuid4())
def _now(): return datetime.now(timezone.utc).isoformat()
def _future(days): return (datetime.now(timezone.utc) + timedelta(days=days)).isoformat()

# ============ CASINOS (15+) ============
CASINOS = []
_casinos_data = [
    ("zoccer", "Zoccer Casino", "https://images.unsplash.com/photo-1606167668584-78701c57f13d?w=400", "https://example.com/aff/zoccer", 4.9, "100% akár 40.000 Ft + 200 IP", 200, 5000, "1-2 óra", "MGA Málta", True, False, True, True, 1, 96.8, "Magas pontszámú legjobb választás 2026-ban.", ["Gyors kifizetés", "Magyar ügyfélszolgálat 0-24", "VIP program", "Magas RTP", "Mobilbarát"], ["Nincs natív app"], ["Magyar", "Angol", "Német"], ["Bankkártya", "Revolut", "Skrill", "Neteller", "Crypto"], ["Pragmatic Play", "Evolution", "NetEnt", "Play'n GO"]),
    ("betscore", "BetScore Casino", "https://images.unsplash.com/photo-1593013820427-9cbf3d6fdb8d?w=400", "https://example.com/aff/betscore", 4.8, "100% akár 70.000 Ft + 150 IP", 150, 7500, "1-3 óra", "Curaçao", False, True, True, True, 2, 96.4, "Sportfogadás + kaszinó egy helyen.", ["Sport + kaszinó", "Élő közvetítés", "Sok bónusz"], ["Wagering 35x"], ["Magyar"], ["Bankkártya", "Revolut", "Banki átutalás"], ["Pragmatic Play", "Hacksaw", "Push Gaming"]),
    ("parimatch", "Parimatch Casino", "https://images.unsplash.com/photo-1551214012-84f95e060dee?w=400", "https://example.com/aff/parimatch", 4.7, "10% wager-free first deposit", 0, 10000, "Max 2 óra", "Curaçao + UKGC", False, True, False, True, 3, 96.5, "Nemzetközi márka, wager-free bónusszal.", ["Wager-free bónusz", "Kiváló sport", "Élő stream"], ["Korlátozott no-deposit"], ["Magyar", "Angol"], ["Visa", "Mastercard", "Skrill", "Crypto"], ["NetEnt", "Microgaming", "Pragmatic"]),
    ("royalsea", "RoyalSea Casino", "https://images.unsplash.com/photo-1518895949257-7621c3c786d7?w=400", "https://example.com/aff/royalsea", 4.6, "200% akár 100.000 Ft + 150 IP", 150, 4000, "1-3 nap", "Curaçao", False, False, True, True, 4, 96.0, "Prémium élő kaszinó hangulat.", ["Élő dealer", "Stílusos UI", "VIP klub"], ["Lassabb kifizetés"], ["Magyar"], ["Bankkártya", "Revolut", "Skrill"], ["Evolution", "Pragmatic Live", "NetEnt"]),
    ("22casino", "22 Casino", "https://images.unsplash.com/photo-1606167668584-78701c57f13d?w=400", "https://example.com/aff/22casino", 4.5, "100% akár 50.000 Ft + 100 IP", 100, 5000, "1-2 óra", "Curaçao", False, False, False, True, 5, 96.2, "Klasszikus stílusú online kaszinó.", ["Tisztességes bónusz", "Sok játék"], ["Lassabb chat"], ["Magyar"], ["Bankkártya", "Banki átutalás"], ["Pragmatic", "Yggdrasil"]),
    ("ritzo", "Ritzo Casino", "https://images.unsplash.com/photo-1593013820427-9cbf3d6fdb8d?w=400", "https://example.com/aff/ritzo", 4.5, "225% akár 250.000 Ft + 300 IP", 300, 3000, "1-3 nap", "Curaçao", True, True, False, True, 6, 96.1, "Magas üdvözlő csomag.", ["Hatalmas bónusz", "300 free spin", "VIP"], ["Wagering 40x"], ["Magyar", "Angol"], ["Crypto", "Revolut", "Bankkártya"], ["Pragmatic", "Push Gaming", "Nolimit"]),
    ("ybets", "YBets Casino", "https://images.unsplash.com/photo-1551214012-84f95e060dee?w=400", "https://example.com/aff/ybets", 4.4, "500% akár 500.000 Ft + 400 IP", 400, 2500, "1-3 nap", "Curaçao", True, True, False, True, 7, 95.8, "Új generációs crypto-barát kaszinó.", ["Hatalmas welcome", "Crypto támogatás"], ["Magas wagering"], ["Magyar"], ["Crypto", "Visa", "Mastercard"], ["Pragmatic", "Hacksaw"]),
    ("spinbetter", "SpinBetter Casino", "https://images.unsplash.com/photo-1518895949257-7621c3c786d7?w=400", "https://example.com/aff/spinbetter", 4.4, "100% akár 200 EUR + 150 IP", 150, 5000, "Max 2 óra", "Curaçao", False, False, False, True, 8, 96.3, "SPINMESTER promóciós kóddal extra.", ["Gyors kifizetés", "Promo kód: SPINMESTER", "Kiváló app"], ["Csak EUR-ban"], ["Magyar", "Angol", "Német"], ["Bankkártya", "Skrill", "Crypto"], ["Pragmatic", "NetEnt", "Quickspin"]),
    ("bison", "Bison Casino", "https://images.unsplash.com/photo-1606167668584-78701c57f13d?w=400", "https://example.com/aff/bison", 4.3, "100% akár 100.000 Ft + 100 IP", 100, 4000, "Max 2 óra", "Curaçao", False, False, False, True, 9, 96.1, "Sweet Bonanza 12 free spin no-deposit.", ["No-deposit free spins", "Sweet Bonanza ajándék"], ["Limitált fizetési opciók"], ["Magyar"], ["Bankkártya", "Revolut"], ["Pragmatic", "Evoplay"]),
    ("vulkanvegas", "Vulkan Vegas", "https://images.unsplash.com/photo-1593013820427-9cbf3d6fdb8d?w=400", "https://example.com/aff/vulkanvegas", 4.3, "100% akár 1.500 EUR + 150 IP", 150, 3500, "1-2 nap", "Curaçao", False, False, False, True, 10, 96.0, "Klasszikus márka, 50 IP befizetés nélkül.", ["50 IP no-deposit", "Telefonszám megerősítéssel"], ["Régies UI"], ["Magyar"], ["Bankkártya", "Skrill", "Neteller"], ["NetEnt", "Microgaming", "Pragmatic"]),
    ("icecasino", "Ice Casino", "https://images.unsplash.com/photo-1551214012-84f95e060dee?w=400", "https://example.com/aff/icecasino", 4.2, "100% akár 1.500 EUR + 270 IP", 270, 3000, "1-2 nap", "Curaçao", False, False, False, True, 11, 95.9, "50 ingyenes pörgetés befizetés nélkül.", ["No-deposit 50 IP", "Gyors regisztráció"], ["Wagering 35x"], ["Magyar"], ["Bankkártya", "Revolut"], ["Pragmatic", "NetEnt"]),
    ("hellspin", "HellSpin Casino", "https://images.unsplash.com/photo-1518895949257-7621c3c786d7?w=400", "https://example.com/aff/hellspin", 4.2, "100% akár 100.000 Ft + 150 IP", 150, 5000, "Max 2 óra", "Curaçao", False, False, False, True, 12, 96.0, "Streamer kedvenc, gyors kifizetés.", ["Stream partner", "Gyors kifizetés"], ["Korlátozott live"], ["Magyar"], ["Bankkártya", "Crypto"], ["Pragmatic", "Push Gaming"]),
    ("fortunejack", "FortuneJack", "https://images.unsplash.com/photo-1606167668584-78701c57f13d?w=400", "https://example.com/aff/fortunejack", 4.4, "150% akár 6 BTC + 50 no-wager IP", 50, 0, "Azonnali", "Curaçao", False, False, True, True, 13, 97.0, "Pure crypto kaszinó, instant kifizetés.", ["100% crypto", "No-wager free spins", "Instant payout"], ["Csak crypto"], ["Magyar", "Angol"], ["BTC", "ETH", "USDT", "LTC"], ["Pragmatic", "Evolution", "Nolimit"]),
    ("safecasino", "SafeCasino", "https://images.unsplash.com/photo-1593013820427-9cbf3d6fdb8d?w=400", "https://example.com/aff/safecasino", 4.1, "100% akár 300.000 Ft + 1200 IP", 1200, 5000, "Max 2 óra", "Curaçao", False, True, False, True, 14, 96.2, "1200 free spin nagy üdvözlő csomag.", ["Óriási FS csomag", "Biztonság"], ["Hosszú wagering"], ["Magyar"], ["Bankkártya", "Revolut", "Crypto"], ["Pragmatic", "Hacksaw"]),
    ("cleobetra", "Cleobetra Casino", "https://images.unsplash.com/photo-1551214012-84f95e060dee?w=400", "https://example.com/aff/cleobetra", 4.1, "100% akár 40.000 Ft + 350 IP", 350, 3000, "1-3 nap", "Curaçao", True, False, False, True, 15, 95.7, "Új márka egyiptomi tematikával.", ["Új márka", "350 IP", "Tematikus dizájn"], ["Új, kevés visszajelzés"], ["Magyar"], ["Bankkártya", "Revolut"], ["Pragmatic", "Evoplay"]),
    ("mostbet", "MostBet", "https://images.unsplash.com/photo-1518895949257-7621c3c786d7?w=400", "https://example.com/aff/mostbet", 4.0, "100% akár 250 EUR + 250 IP", 250, 2000, "Max 2 óra", "Curaçao", False, True, False, True, 16, 95.8, "Sport + kaszinó kombináció, VIP no-deposit.", ["VIPFSMOSTBET kód", "Sport és kaszinó"], ["Wagering 60x az IP-re"], ["Magyar", "Angol"], ["Bankkártya", "Crypto", "Revolut"], ["Pragmatic", "Microgaming"]),
]

for (slug, name, logo, aff, rating, bonus, fs, mindep, payout, lic, is_new, is_hot, is_crypto, has_live, rank, rtp, desc, pros, cons, langs, payment, providers) in _casinos_data:
    CASINOS.append({
        "id": _id(),
        "slug": slug,
        "name": name,
        "logo_url": logo,
        "affiliate_url": aff,
        "rating": rating,
        "welcome_bonus": bonus,
        "free_spins": fs,
        "min_deposit": mindep,
        "payout_time": payout,
        "license": lic,
        "languages": langs,
        "payment_methods": payment,
        "game_providers": providers,
        "pros": pros,
        "cons": cons,
        "description": desc,
        "full_review": desc + " A " + name + " egy megbízható választás 2026-ban, kiváló bónuszokkal és gyors kifizetéssel. Magyar nyelvű felület és ügyfélszolgálat biztosított.",
        "is_new": is_new,
        "is_hot": is_hot,
        "is_exclusive": rank <= 3,
        "is_crypto": is_crypto,
        "has_live_casino": has_live,
        "has_sports": "sport" in name.lower() or rank in [2,3,7,16],
        "rank": rank,
        "rtp": rtp,
        "created_at": _now(),
    })

# Build casino_id lookup
_casino_by_slug = {c["slug"]: c for c in CASINOS}

# ============ BONUSES ============
BONUSES = []
_bonus_data = [
    ("zoccer", "welcome", "Zoccer 100% üdvözlő bónusz + 200 IP", "100% akár 40.000 Ft + 200 ingyen pörgetés", None, 30, 50000, 5000, 30, False),
    ("betscore", "welcome", "BetScore 100% bónusz", "100% akár 70.000 Ft + 150 IP", None, 35, 80000, 7500, 30, True),
    ("vulkanvegas", "no_deposit", "Vulkan Vegas 50 IP befizetés nélkül", "50 ingyen pörgetés Big Bass Splash-en", None, 5, 25, None, 3, False),
    ("icecasino", "no_deposit", "Ice Casino 50 IP", "50 ingyen pörgetés befizetés nélkül", None, 5, 7500, None, 3, False),
    ("bison", "no_deposit", "Bison 12 IP Sweet Bonanza-n", "12 ingyen pörgetés befizetés nélkül", None, 30, 10000, None, 3, True),
    ("mostbet", "no_deposit", "MostBet 50 IP promokóddal", "50 ingyen pörgetés Coin Strike / Hold and Win", "VIPFSMOSTBET", 60, 22000, None, 5, False),
    ("spinbetter", "no_deposit", "SpinBetter 200 IP", "200 ingyen pörgetés Sweet Bonanza-n", "HU200", 20, 10000, None, 5, True),
    ("ritzo", "welcome", "Ritzo prémium üdvözlő", "225% akár 250.000 Ft + 300 IP", None, 40, 250000, 3000, 30, False),
    ("ybets", "welcome", "YBets mega üdvözlő", "500% akár 500.000 Ft + 400 IP", None, 45, 500000, 2500, 30, True),
    ("fortunejack", "free_spins", "FortuneJack 50 no-wager IP", "50 ingyen pörgetés wagering NÉLKÜL", None, 0, None, None, 7, True),
    ("parimatch", "cashback", "Parimatch heti cashback", "10% wager-free heti cashback minden veszteségre", None, 0, None, None, 7, False),
    ("royalsea", "welcome", "RoyalSea prémium üdvözlő", "200% akár 100.000 Ft + 150 IP", None, 35, 100000, 4000, 21, False),
    ("hellspin", "reload", "HellSpin pénteki reload", "50% reload bónusz akár 30.000 Ft", "FRIDAY50", 30, 30000, 3000, 7, False),
    ("safecasino", "welcome", "SafeCasino 1200 IP csomag", "100% akár 300.000 Ft + 1200 IP 4 részletben", None, 35, 300000, 5000, 30, False),
    ("cleobetra", "welcome", "Cleobetra egyiptomi welcome", "100% akár 40.000 Ft + 350 IP", None, 35, 40000, 3000, 30, True),
    ("22casino", "welcome", "22 Casino tisztességes welcome", "100% akár 50.000 Ft + 100 IP", None, 30, 50000, 5000, 30, False),
    ("hellspin", "free_spins", "HellSpin keddi IP boost", "100 ingyen pörgetés keddenként", "TUESDAY100", 25, 15000, 2000, 1, False),
    ("zoccer", "vip", "Zoccer VIP cashback", "20% havi cashback VIP-tagoknak", None, 0, None, None, 30, False),
    ("ritzo", "free_spins", "Ritzo szerdai 100 IP", "100 ingyen pörgetés szerdánként", "WEDFS100", 35, 8000, 2000, 1, False),
    ("ybets", "cashback", "YBets napi cashback", "5% napi cashback minden veszteségre", None, 1, None, None, 1, False),
]

for (slug, btype, title, amount, code, wager, max_co, min_dep, days, exclusive) in _bonus_data:
    c = _casino_by_slug.get(slug)
    if not c: continue
    is_new = c["is_new"]
    BONUSES.append({
        "id": _id(),
        "casino_id": c["id"],
        "casino_name": c["name"],
        "casino_logo": c["logo_url"],
        "type": btype,
        "title": title,
        "amount_text": amount,
        "promo_code": code,
        "wagering": wager,
        "max_cashout_huf": max_co,
        "min_deposit_huf": min_dep,
        "valid_days": days,
        "expires_at": _future(days + 7),
        "description": f"{title}. A bónusz feltételei: {wager}x wagering, érvényesség {days} nap. {'Promóciós kód: ' + code if code else ''}",
        "affiliate_url": c["affiliate_url"],
        "is_exclusive": exclusive,
        "is_new": is_new,
        "created_at": _now(),
    })

# ============ SPORTSBOOKS ============
SPORTSBOOKS = []
_sb_data = [
    ("zoccer-sport", "Zoccer Sport", 5.0, "Bónusz: 40.000 Ft", 96.76, 4.5, 35, True, True, False, 1, True, False, ["Magas payout", "Magyar nyelv", "Élő stream"], ["Nincs app"]),
    ("betscore-sport", "BetScore Sport", 4.5, "Bónusz: 70.000 Ft", 96.17, 5.2, 30, True, True, True, 2, False, True, ["Gyors kifizetés", "Mobil app"], ["Limitált live opciók"]),
    ("golazzo", "Golazzo", 4.5, "Bónusz: 200.000 Ft + 20% szelvény boost", 95.12, 5.8, 35, True, True, False, 3, False, True, ["Hatalmas bónusz", "20% szelvény boost"], ["Komplex felület"]),
    ("boabet", "BoaBet", 4.5, "Bónusz: 40.000 Ft + heti ingyenes fogadás", 96.67, 4.8, 32, True, True, False, 4, False, False, ["Heti free bet", "MGA licenc"], ["Régies UI"]),
    ("betrepublic", "BetRepublic", 4.5, "Bónusz: 100.000 Ft", 96.49, 5.0, 28, True, True, False, 5, True, False, ["Nagy welcome", "Új márka", "Magyar"], ["Kevés tapasztalat"]),
    ("cashed", "Cashed", 4.5, "Bónusz: 40.000 Ft", 96.50, 5.1, 30, True, True, False, 6, False, False, ["Anjouan + Curaçao", "Tisztességes"], ["Lassú chat"]),
    ("supabet", "Supabet", 4.0, "Bónusz: 35.000 Ft", 94.37, 5.5, 25, True, False, False, 7, False, False, ["Megbízható", "Sok piac"], ["Nincs streaming"]),
    ("onlyspins", "OnlySpins", 4.0, "Bónusz: 80.000 Ft", 98.25, 4.5, 30, True, True, False, 8, False, True, ["98.25% payout!", "Magas oddsok"], ["Új márka"]),
    ("sportaza", "Sportaza", 4.0, "Bónusz: 35.000 Ft", 95.00, 5.4, 28, True, True, False, 9, False, False, ["Sok promóció", "Mobile-first"], ["Limitált tippmix"]),
    ("powbet", "Powbet", 4.0, "Bónusz: 40.000 Ft", 96.00, 4.8, 30, True, False, False, 10, False, False, ["Legjobb foci oddsok", "95.2% payout"], ["Nincs live stream"]),
]

for (slug, name, rating, bonus, payout, margin, sports, live, stream, app, rank, is_new, is_hot, pros, cons) in _sb_data:
    SPORTSBOOKS.append({
        "id": _id(),
        "slug": slug,
        "name": name,
        "logo_url": "https://images.unsplash.com/photo-1574629810360-7efbbe195018?w=400",
        "affiliate_url": f"https://example.com/aff/{slug}",
        "rating": rating,
        "welcome_bonus": bonus,
        "payout_percent": payout,
        "margin_percent": margin,
        "sports_count": sports,
        "live_betting": live,
        "live_streaming": stream,
        "has_app": app,
        "languages": ["Magyar", "Angol"],
        "payment_methods": ["Bankkártya", "Revolut", "Skrill", "Banki átutalás"],
        "license": "Curaçao GCB" if rank > 3 else "MGA Málta",
        "pros": pros,
        "cons": cons,
        "description": f"{name} - kiváló magyar nyelvű sportfogadó iroda, payout %{payout}.",
        "rank": rank,
        "is_new": is_new,
        "is_hot": is_hot,
        "created_at": _now(),
    })

# ============ ARTICLES (15+ strategies + guides + tips) ============
ARTICLES = []
_articles_data = [
    # Stratégia cikkek
    ("arbitrage-fogadasi-strategia", "Arbitrázs (Surebet) Fogadási Stratégia – Garantált Profit?", "strategy", "stratégia",
     "Az arbitrázs egy biztos profitot ígérő fogadási stratégia, amikor különböző bukmékerek eltérő oddsait használjuk ki egyszerre.",
     """## Mi az arbitrázs fogadás?

Az **arbitrázs fogadás** (más néven *surebet*) olyan stratégia, amely **kihasználja a bukmékerek közötti odds-különbségeket**. Ha két bukméker ugyanarra a sporteseményre eltérő oddsokat kínál, lehet, hogy mindkét kimenetel megfogadásával **biztos profithoz juthatsz**, függetlenül attól, melyik fél nyer.

## Hogyan működik a matematika?

Az arbitrázs feltétele:  
**1/odds_A + 1/odds_B < 1**

Példa: Real Madrid – Barcelona  
- BetScore: Real győz @ **2.10**  
- Zoccer: Barca vagy döntetlen @ **2.05**  
- 1/2.10 + 1/2.05 = 0.476 + 0.488 = **0.964** → **3.6% biztos profit!**

## Gyakorlati példa 100.000 Ft tétre

| Tét | Odds | Nyeremény |
|-----|------|-----------|
| 49.300 Ft Real-ra @2.10 | 2.10 | 103.530 Ft |
| 50.700 Ft Barca/X-re @2.05 | 2.05 | 103.935 Ft |

**Függetlenül a végeredménytől: ~3.500 Ft tiszta profit minden 100.000 Ft tétre.**

## A BonuszVadász Arbitrázs Kalkulátor

Használd ingyenes [Arbitrázs Kalkulátorunkat](/kalkulator/arbitrage), ami automatikusan kiszámolja:
- Pontosan mennyit kell hova tenned
- A garantált profitod %-ban és Ft-ban
- ROI-t

## Buktatók

⚠️ **Számla limitálás**: a bukmékerek nem szeretik az arbitrázs játékosokat. Hosszú távon limitálhatják fiókodat.  
⚠️ **Odds változás**: pár másodperc alatt megváltozhatnak az oddsok.  
⚠️ **Stake limitek**: korlátozhatják, mekkora összeget tehetsz egy fogadásra.

## Mikor érdemes elkezdeni?

Ha legalább **3-4 bukméker** fiókkal rendelkezel, és napi **30+ perc** időd van figyelni az oddsokat, az arbitrázs **havi 5-15% bankroll növekedést** jelenthet kockázat nélkül.

🎯 **Tipp**: Kezdj 50-100 ezer Ft bankrollal, és mindig használd az arbitrázs kalkulátorunkat!""",
     "https://images.unsplash.com/photo-1543699565-003b8adda5fc?w=800", True, 12, ["arbitrage", "stratégia", "profi"], 1284),

    ("kelly-criterion-tetkalkulator", "Kelly Criterion – Az Optimális Tét Méret Tudománya", "strategy", "stratégia",
     "A Kelly Criterion matematikai módszer az ideális tétméret meghatározására, amellyel maximalizálható a bankrollod növekedése.",
     """## Mi a Kelly Criterion?

A **Kelly Criterion** egy 1956-ban kidolgozott matematikai formula, amely meghatározza az **optimális tétméretet** a bankroll-od százalékában. Olyan profi fogadók használják, mint **Tony Bloom** vagy **Bill Benter**.

## A Kelly képlet

**f = (b·p − q) / b**

ahol:
- **f** = a bankroll százaléka, amit feltehetsz
- **b** = decimális odds − 1 (pl. 2.50 → 1.50)
- **p** = a saját becsült valószínűséged
- **q** = 1 − p

## Gyakorlati példa

Premier League: Manchester City – Crystal Palace  
- Odds: **1.40** a City-re  
- Szerinted a City **80%-ban** nyer

**f = (0.40 × 0.80 − 0.20) / 0.40 = 0.12 / 0.40 = 30%**

Ha 200.000 Ft a bankrollod → **60.000 Ft a Kelly-tét**.

## Miért használj fél vagy negyed Kelly-t?

⚠️ A **teljes Kelly** túl kockázatos: kisebb bukásnál is jelentős veszteség. A **profik 25-50%-os Kelly-t** használnak.

| Kelly arány | Tét | Kockázat |
|-------------|-----|----------|
| Teljes Kelly | 60.000 Ft | Magas |
| Fél Kelly | 30.000 Ft | Mérsékelt |
| Negyed Kelly | 15.000 Ft | Alacsony |

## A BonuszVadász Kelly Kalkulátor

Beírod a bankrollod, becsléseidet és oddsokat → [Kelly Kalkulátorunk](/kalkulator/kelly) megadja a pontos tétméretet.

## Mikor NE használd Kelly-t?

❌ Ha a becsült valószínűségedben bizonytalan vagy (értsd: nem volt 100+ hasonló adatpont)  
❌ Ha a bankrollod kicsi (<50.000 Ft) – akkor inkább flat-betting  
❌ Ha érzelmi alapon fogadsz – Kelly objektivitást vár""",
     "https://images.unsplash.com/photo-1556761175-5973dc0f32e7?w=800", True, 10, ["kelly", "matematika", "bankroll"], 952),

    ("value-bet-fogadasi-strategia", "Value Bet – A Profi Fogadás Alapja", "strategy", "stratégia",
     "A value bet az, amikor a bukméker oddsa magasabb, mint az esemény valós valószínűsége. Ez a profitábilis fogadás titka.",
     """## Mi a value bet?

Egy **value bet** az, amikor a bukméker által kínált **odds magasabb**, mint amennyi a kimenetel valós valószínűsége indokolná.

## A value formula

**Value = (Odds × Saját valószínűség) − 1**

- Ha Value > 0 → **POZITÍV** value (érdemes feltenni)
- Ha Value < 0 → **NEGATÍV** value (kerüld)

## Konkrét példa

Real Madrid – Getafe meccs:  
- Bukméker odds: **1.50**
- Becsült valószínűség: **75%** (a Real otthon nagyon erős)

Value = (1.50 × 0.75) − 1 = **+12.5%** → ez egy szép pozitív value bet!

## Mi kell hozzá?

1. **Saját elemzés** (statisztika, forma, sérültek, hazai/idegenbeli teljesítmény)
2. **Több bukméker összehasonlítása** – mindig a legjobb oddsra fogadj
3. **Türelem** – nem minden meccsen lesz value

## A profitábilis value bet 5 kritériuma

✅ Pozitív EV (Expected Value)  
✅ Megbízható, statisztikailag alátámasztott becslés  
✅ Likvid piac (sok pénz forog rajta)  
✅ Closing Line Value (CLV) figyelése  
✅ Hosszú távú gondolkodás (rövid távon szerencse, hosszú távon képesség)

## A BonuszVadász Value Bet Kalkulátor

[Itt használhatod](/kalkulator/value-bet) – beírod az oddsot és a saját becslésed, kiszámolja a value-t.""",
     "https://images.unsplash.com/photo-1606326608690-4e0281b1e588?w=800", True, 8, ["value", "ev", "profi"], 778),

    ("bankroll-management", "Bankroll Management – A Túlélés Művészete", "strategy", "stratégia",
     "A bankroll management a leghosszabb távon profitábilis játékosok titka. Tanuld meg, hogyan kezeld a pénzed.",
     """## Mi a bankroll?

A **bankroll** az a pénzösszeg, amit kizárólag fogadásra különítettél el. **SOHA** ne fogadj azzal a pénzzel, amire a megélhetésedhez vagy számláid kifizetéséhez szükséged van.

## A 4 alap bankroll szabály

### 1. Flat betting (lapos tétezés)
Minden fogadás a bankroll **1-3%-a**, függetlenül az oddstól.

**Példa**: 500.000 Ft bankroll → 5.000-15.000 Ft per fogadás

### 2. Százalékos tétezés
Mindig az **aktuális** bankroll %-át fogadod meg (növekszik/csökken veled).

### 3. Kelly Criterion
Matematikailag optimális, de magas variancia. **Fél Kelly** ajánlott.

### 4. Konfidenciasáv tétezés
- Erős fogadás: bankroll 5%
- Közepes: 2-3%
- Spekulatív: 1%

## A 3 leggyakoribb bankroll hiba

❌ **Tilt** – veszítés után megduplázás (Martingale = csőd)  
❌ **Túlfogadás** – egész heti bankroll egy meccsre  
❌ **Visszanyerés** – elveszett pénz "visszaszerzése" érzelmi alapon

## Bankroll-növekedés matematika

Ha az **edge-ed +3%** (átlagos profi szint), és **flat 2% tétekkel** játszol, akkor:
- 100 fogadás: várható **+6% bankroll**
- 1000 fogadás: várható **+60% bankroll**
- 10.000 fogadás: várható **6x bankroll**

Ezt nevezik a **profitábilis fogadás matematikájának**.

## A BonuszVadász Bankroll Tervező

[Számold ki itt](/kalkulator/bankroll) – mennyit tehetsz egy meccsre, és mennyi a kockázati szinted.""",
     "https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=800", False, 7, ["bankroll", "kezdő", "alapok"], 631),

    ("over-under-strategia", "Over/Under Fogadási Stratégia – Gólok Számára", "strategy", "stratégia",
     "Az Over/Under egy egyszerű és népszerű fogadási típus. Mi a profi módja a góltotál elemzésének?",
     """## Mi az Over/Under?

Az **Over/Under** (felett/alatt) fogadásnál azt jósolod, hogy egy meccsen a gólok / pontok összes száma **TÖBB** vagy **KEVESEBB** lesz, mint egy meghatározott szám (általában 2.5 a fociban).

## Példa: Premier League meccs

- **Over 2.5 gólok @ 1.85** → ha 3+ gól esik, nyersz
- **Under 2.5 gólok @ 2.00** → ha 0-2 gól esik, nyersz

## Hol találsz value-t?

### 1. Csapatstatisztikák
- **Hazai átlag góldobás**: 1.8/meccs
- **Idegen átlag góldobás**: 1.4/meccs  
- **Várható**: ~3.2 gól → Over 2.5 valószínűsége ~63%

Ha az odds **1.85**, akkor implied probability = 54%. **Value = +17%!**

### 2. xG (Expected Goals)
A modern statisztika legjobb metrikája. Ha mindkét csapat xG > 1.4, valószínűleg gólfeszt lesz.

### 3. Edzői taktika
- **Pep Guardiola** (Manchester City) – átlag 3.2 gól/meccs
- **Diego Simeone** (Atlético) – átlag 2.1 gól/meccs

## Top tippek

🎯 **Liga-specifikus tudás**: A holland Eredivisie az Over 2.5 paradicsoma (átlag 3.4 gól), a francia Ligue 1 alacsonyabb (átlag 2.5).

🎯 **Élő (in-play) fogadás**: ha 60. percig 0-0, az Under oddsai csökkennek → érdemes lehet Over-t fogadni 70-75%-os value-val.

🎯 **Asian Total**: ha bizonytalan vagy, Asian Total 2.5 / 3.0 split csökkenti a kockázatot.

## A BonuszVadász Tippje

A legtöbb profi **kerüli az Under 2.5-öt**, mert egy random gól tönkreteszi. **Inkább Over 1.5** vagy **Over 3.5** – mindkettő statisztikailag stabilabb.""",
     "https://images.unsplash.com/photo-1551958219-acbc608c6377?w=800", False, 6, ["over", "under", "foci"], 524),

    ("asian-handicap-magyarazva", "Asian Handicap – Profi Foci Fogadás", "strategy", "stratégia",
     "Az Asian Handicap (AH) a profi foci fogadók kedvence: kiküszöböli a döntetlent, és sokszor jobb oddsokat kínál.",
     """## Mi az Asian Handicap?

Az **Asian Handicap** (AH) egy olyan fogadási típus, ami **virtuális góladvantage-t** vagy hátrányt ad egy csapatnak. Eltünteti a döntetlen lehetőséget.

## AH típusok

| AH érték | Példa | Mit jelent? |
|----------|-------|-------------|
| -0.5 | Liverpool -0.5 | Liverpool-nak nyernie kell |
| -1.0 | Liverpool -1.0 | Liverpool 1+ góllal nyerjen (push 1 gól diff esetén) |
| -1.5 | Liverpool -1.5 | Liverpool 2+ góllal nyerjen |
| +0.5 | Brentford +0.5 | Brentford nyer VAGY döntetlen |
| +1.0 | Brentford +1.0 | Brentford nyer/döntet/1 gólos vereség (push) |

## Quarter Handicap (negyedes)

Az AH **-0.75** vagy **+0.25** különleges, mert **fél tét két irányban**:
- **AH -0.75 a Liverpool-ra**:
  - Fél tét @ AH -0.5 (Liverpool nyerjen)
  - Fél tét @ AH -1.0 (Liverpool 2+ góllal nyerjen vagy push 1 gól diff esetén)

## Mikor érdemes AH-t fogadni?

✅ **Esélyes győztes**: ha 1.30-as a sima odds, AH -1.5 @ 1.80 jobb érték  
✅ **Underdog védelem**: AH +0.5 megvéd a döntetlentől  
✅ **Magas score várható**: AH -2.5 nagy oddsokkal

## Profitábilis példa

Real Madrid – Almeria  
- 1X2: Real @ 1.20 (boring)
- AH Real -1.5 @ 1.65  
- AH Real -2.5 @ 2.80  
- AH Real -3.5 @ 4.50

Ha úgy gondolod **70%-ban nyer 3+ góllal a Real**, akkor:
Value = 0.70 × 4.50 − 1 = **+2.15 = +215% EV!**

## A BonuszVadász Tippje

Az AH a **value vadászok kedvence**. Magas oddsok + statisztikailag stabil módszer = profi profit.""",
     "https://images.unsplash.com/photo-1518604666860-9ed391f76460?w=800", False, 9, ["asian handicap", "foci", "profi"], 412),

    ("martingale-strategia-rossz", "Miért Bukik MINDIG a Martingale Stratégia?", "strategy", "stratégia",
     "A Martingale a leghíresebb 'biztos' nyerő stratégia – mégis 100%-ban a játékos bukásával végződik. Itt a matematikai bizonyíték.",
     """## Mi a Martingale?

A **Martingale** stratégia szerint mindig **megduplázod** a tétedet vesztés után, hogy egy nyertes fogadással visszakeresd az összes veszteségedet plusz az eredeti nyereséget.

## A "csodálatos" matematika

| Forduló | Tét | Veszteség | Nyeremény ha most nyer |
|---------|-----|-----------|------------------------|
| 1 | 10.000 | -10.000 | +10.000 |
| 2 | 20.000 | -30.000 | +10.000 |
| 3 | 40.000 | -70.000 | +10.000 |
| 4 | 80.000 | -150.000 | +10.000 |
| 5 | 160.000 | -310.000 | +10.000 |
| 6 | 320.000 | -630.000 | +10.000 |
| 7 | 640.000 | -1.270.000 | +10.000 |

**Probléma**: 7 vesztés után **1.27 millió Ft veszteség** – és még csak 10.000 Ft profitra vársz!

## Miért NEM működik?

❌ **Kaszinó table limit**: a legtöbb rulett asztalon max 1000€ a tét. 8-9 vesztés után **nem tudsz tovább duplázni**.

❌ **Bankroll korlát**: senki normális ember nem rak fel 1.27 millió Ft-ot egy 10.000 Ft-os nyeremény reményében.

❌ **Variancia**: a "soha 7-szer egymás után nem veszthet" hazugság. 1-es valószínűség: (18/37)^7 = **0.0095 = 1%** – minden 100. próbálkozásnál bekövetkezik.

## A matematikai bizonyíték

A rulett **House Edge**: -2.7% (európai). A Martingale **nem változtatja meg** a várható értéket. Hosszú távon **mindenki bukik 2.7%-ot** a tétjéből, függetlenül a stratégiától.

## Hasonló veszélyes stratégiák

⚠️ **Fibonacci**: lassabb, de szintén bukásra ítélt  
⚠️ **D'Alembert**: kevésbé agresszív Martingale  
⚠️ **Labouchere**: bonyolult, ugyanaz a végkifejlet

## Mi A HELYES STRATÉGIA?

✅ **Flat betting** – minden fogadás egyforma méret  
✅ **Kelly Criterion** – matematikailag optimális  
✅ **Value betting** – csak ha pozitív EV-d van  
✅ **Bankroll management** – soha többet, mint amennyit elveszíthetsz

## A BonuszVadász őszinte üzenete

A Martingale **eladható** marketing – a kaszinók szeretik, mert minden Martingale-játékos VESZÍT a végén. Inkább tanuld meg a [bankroll management-et](/strategia/bankroll-management) és a [value bet](/strategia/value-bet-fogadasi-strategia) alapjait.""",
     "https://images.unsplash.com/photo-1606503153255-59d8b8b82176?w=800", False, 6, ["martingale", "kockázat", "figyelmeztetés"], 1043),

    # Sportág specifikus
    ("foci-fogadasi-strategiak", "Foci Fogadási Stratégiák – A Teljes Útmutató", "strategy", "foci",
     "A foci a világ legnépszerűbb sportja, és a fogadás is itt a legváltozatosabb. Itt az összes stratégia részletesen.",
     """## A legnépszerűbb foci fogadási piacok

### 1X2 (alap fogadás)
A klasszikus: 1 (hazai), X (döntetlen), 2 (vendég). **Margin**: 4-6%.

### Asian Handicap (AH)
Profi piac, döntetlen kiküszöbölve. [Részletes útmutató itt](/strategia/asian-handicap-magyarazva).

### Over/Under (góltotál)
2.5 a leggyakoribb. Statisztikai elemzés alapja.

### Both Teams To Score (BTTS)
Mindkét csapat gólt szerez? Igen/Nem. Magas variancia, de jó oddsok.

### Pontos eredmény
Magas odds (8-15), de nagyon nehéz eltalálni. Csak spekulatív tétekre.

### Cards / Corner
Lapok és szögletek piaca – sokszor jobb value, mint a fő piacok.

## 5 profi foci stratégia

### Stratégia #1: Liga-specializáció
Specializálódj **1-2 ligára** (pl. NB I + Premier League). 90%-ot tudj minden csapatról.

### Stratégia #2: xG modellezés
Az **Expected Goals** a modern foci legjobb metrikája. Használd statisztikai adatbázisokat (FBref, Understat).

### Stratégia #3: Closing Line Value (CLV)
Ha mindig **JOBB oddson** fogadsz, mint a meccs előtti záró odds → hosszú távon profitábilis vagy.

### Stratégia #4: Live in-play scalping
60. percig figyelj. Ha 0-0 és egy csapat dominál → Over 1.5 / Next goal nagy value.

### Stratégia #5: Cards piaca
Az élvonalbeli foci átlag 4.5 lap/meccs. Ha 2 forrófejű csapat (Atlético, Sevilla) – Over 5.5 gyakran value.

## Top 5 magyar bajnokság, amire érdemes fogadni

1. **NB I** - hazai, könnyen elemezhető
2. **Premier League** - legpiacképesebb
3. **La Liga** - taktikai mélység
4. **Bundesliga** - magas score-os meccsek
5. **Bajnokok Ligája** - prémium piac

## A BonuszVadász napi tippjei

Nálunk **minden nap** közzétesszük a top 3-5 elemzett tippünket. [Iratkozz fel](/feliratkozas), és megkapod őket emailben naponta!""",
     "https://images.unsplash.com/photo-1551958219-acbc608c6377?w=800", True, 11, ["foci", "stratégia"], 1556),

    # KASZINÓ ÚTMUTATÓK
    ("blackjack-basic-strategy", "Blackjack Basic Strategy – A Tudományos Mód", "casino_guide", "blackjack",
     "A Blackjack az egyetlen kaszinó játék, ahol a játékos képessége számít. Basic Strategy + kártyaszámolás = nyertes házifeladat.",
     """## Mi a Basic Strategy?

A **Basic Strategy** egy matematikailag bizonyított döntési táblázat, amely megmondja, mit kell tenned **minden lehetséges helyzetben** a blackjackben: hit, stand, double, split, surrender.

A Basic Strategy követésével a **house edge ~0.5%-ra csökken** (a tipikus 2-5%-ról).

## A 10 legfontosabb basic strategy szabály

1. **Mindig stand 17+-on** (kemény kéz)
2. **Mindig hit 11 vagy kevesebb** ha nincs Ász
3. **Double 11-en** mindig (kivéve Dealer Ász)
4. **Double 10-en** ha Dealer 2-9
5. **Soft 17 (A+6) – mindig hit** (vagy double 3-6 Dealer)
6. **Mindig split Ász és 8-ast**
7. **SOHA NE split 5-öst vagy 10-est**
8. **Stand 12-16 ha Dealer 2-6** (Dealer bust valószínű)
9. **Hit 12-16 ha Dealer 7-A** (te kellesz a magas számhoz)
10. **Surrender 16 vs Dealer 9/10/A**, ha lehet

## Mikor érdemes kártyaszámolni?

**Hi-Lo rendszer** a legismertebb:
- Alacsony kártyák (2-6): **+1**
- Semleges (7-9): **0**
- Magas (10-A): **-1**

Ha a **true count** pozitív, **növeld a téted**. Ha negatív, **csökkentsd**.

⚠️ Online kaszinóban a deck minden kéz után újrakeveredik → **kártyaszámolás NEM működik**. Csak fizikai kaszinókban vagy néhány **élő dealeres** asztalon.

## Top online blackjack oldalak (BonuszVadász ajánlat)

[Lásd a Top kaszinó toplistát](/kaszinok) – ahol a legjobb live blackjack asztalokat találod (Evolution Gaming, Pragmatic Play Live).

## Variánsok

- **Classic** – 1 deck, klasszikus szabályok
- **Vegas Strip** – 4 deck, jobb playerhez
- **European** – 2 deck, no hole card
- **Blackjack Switch** – cserélhetsz kártyát kezek között
- **Lightning Blackjack** – 2-25x multiplikátorok!

## A BonuszVadász Tippje

A Blackjack az **EGYETLEN** kaszinó játék, ahol matematikailag esélyed van a kaszinó ellen. **Basic Strategy + jó RTP asztal + bankroll management** = hosszú távon kis profit lehetséges.""",
     "https://images.unsplash.com/photo-1606167668584-78701c57f13d?w=800", True, 9, ["blackjack", "stratégia", "kaszinó"], 887),

    ("rulett-strategiak-rendszerek", "Rulett Stratégiák és Rendszerek – Profi Útmutató", "casino_guide", "rulett",
     "A rulett a kaszinó királya. Bemutatjuk a 7 leghíresebb stratégiát: melyik működik, melyik nem.",
     """## A rulett típusai

### Európai rulett 🇪🇺 (ajánlott!)
- 37 zseb (0-36)
- House edge: **2.70%**

### Francia rulett 🇫🇷 (legjobb!)
- 37 zseb, de **La Partage** szabály
- Páros tét esetén 50% visszatérítés 0-nál
- House edge: **1.35%** ← LEGJOBB!

### Amerikai rulett 🇺🇸 (kerüld!)
- 38 zseb (00 plusz)
- House edge: **5.26%**

## A 7 leghíresebb stratégia

### 1. Martingale ❌ NEM ajánlott
Duplázás vesztés után. [Részletes elemzés](/strategia/martingale-strategia-rossz).

### 2. Reverse Martingale (Paroli) ⚠️
Duplázás **nyerés** után. Egy nyertes sorozat → nagy profit, de egyetlen veszteség mindent visszavesz.

### 3. Fibonacci 🟡
Tételek a Fibonacci sorozat szerint (1, 1, 2, 3, 5, 8, 13...). Lassabb, mint Martingale, de szintén nem bizonyítottan profitábilis.

### 4. D'Alembert 🟡
+1 vesztés után, -1 nyerés után. Konzervatívabb, kevésbé hatékony.

### 5. Labouchere 🟡
Egy számsort írsz fel, az első+utolsó tét. Nyertes után törlöd, vesztes után hozzáadod. Bonyolult.

### 6. James Bond stratégia 🟡
- 14 chip: 19-36 (high)
- 5 chip: 13-18 (line)
- 1 chip: 0 (zero)

Lefedi a 67% kombinációt, de a 8 szám (1-12) elveszítésével.

### 7. Flat Betting ✅ AJÁNLOTT
Minden tét egyforma. Hosszú távon **a leghosszabb játékidő** ezzel.

## A profi rulett játékos titka

🎯 **Játssz mindig francia rulettet** (La Partage)  
🎯 **Páros téteket fogadj** (red/black, odd/even, high/low) - 50% visszafizetés 0-nál  
🎯 **Bankroll management**: maximum 2-3% tét egy fordulóban  
🎯 **Tűzz ki nyereség- és veszteségkorlátot** és tartsd magad hozzá  
🎯 **Ne hagyd magad sorsbahúzva** - a rulett **nem fizet a "szerencséd" alapján**

## Mítoszok lebuktatva

❌ **"A piros 10x egymás után, most a fekete jön"** – nem. Minden pörgetés független.  
❌ **"A 7-es szám szerencsés"** – nem. Minden számnak ugyanaz az esélye.  
❌ **"Több hét után 'forrók' a számok"** – nem. Random Number Generator.""",
     "https://images.unsplash.com/photo-1759701547315-cc8b7f2100f3?w=800", True, 10, ["rulett", "stratégia"], 743),

    ("slot-rtp-volatilitas-utmutato", "Nyerőgépek RTP & Volatilitás – A Profi Útmutató", "casino_guide", "slot",
     "Az RTP és a volatilitás a két legfontosabb metrika nyerőgépeknél. Itt megtanulod, mit válassz.",
     """## Mi az RTP?

**RTP = Return To Player** – mennyit ad vissza átlagosan a slot **hosszú távon**.

- **96%+ RTP** = jó slot
- **94-95% RTP** = átlagos
- **<93% RTP** = kerüld

## Top 10 magas RTP nyerőgép 2026-ban

| # | Slot neve | Provider | RTP |
|---|-----------|----------|-----|
| 1 | Mega Joker | NetEnt | **99.0%** |
| 2 | Ugga Bugga | Playtech | 99.07% |
| 3 | Book of 99 | Relax | 99% |
| 4 | Goblin's Cave | Playtech | 99.32% |
| 5 | Blood Suckers | NetEnt | 98% |
| 6 | Starmania | NextGen | 97.87% |
| 7 | White Rabbit | BTG | 97.72% |
| 8 | Steam Tower | NetEnt | 97% |
| 9 | Wild Wild West | NetEnt | 96.81% |
| 10 | Big Bass Splash | Pragmatic | 96.71% |

## Mi a volatilitás?

A **volatilitás** (variancia) megmondja, milyen **kockázatos** egy slot:

- **Low** (alacsony): gyakori, kis nyeremények (Starburst)
- **Medium** (közepes): kiegyensúlyozott (Gonzo's Quest)
- **High** (magas): ritka, nagy nyeremények (Dead or Alive II, Money Train 3)

## Melyik a NEKED való?

| Bankroll | Stratégia | Volatilitás |
|----------|-----------|-------------|
| 10-30.000 Ft | Hosszú játék, kis nyeremények | Low |
| 30-100.000 Ft | Vegyes | Medium |
| 100.000+ Ft | Vadász a nagy nyereményre | High |

## A wagering trükk

Ha **bónuszt forgatsz vissza**, válassz:
- **Magas RTP** (96%+)  
- **Medium volatilitás** (stabil pörgetés)
- **Alacsony max win** (gyorsabban "kipörgeted")

NE használj high-volatility slotot bonusra – túl gyakran 0-ra mész.

## Top slot kategóriák

- **Megaways**: változó vonalak (Bonanza, White Rabbit)
- **Cluster Pays**: 5+ azonos szimbólum (Reactoonz)
- **Hold & Win**: respin mechanika (Big Bass)
- **Buy Bonus**: vehetsz bónuszkört (Money Train, Sugar Rush)
- **Progressive Jackpot**: növekvő nyeremény (Mega Moolah)

## A BonuszVadász slot ajánlója

Új slot havonta. [Iratkozz fel](/feliratkozas) és megkapod a top friss slot teszteléseinket!""",
     "https://images.unsplash.com/photo-1606167668584-78701c57f13d?w=800", True, 8, ["slot", "rtp", "kaszinó"], 1102),

    # NAPI TIPPEK
    ("napi-tipp-real-madrid-barcelona-2026-05-20", "Real Madrid – Barcelona Tipp (Klasszikus El Clásico)", "tip", "foci",
     "El Clásico tipp + elemzés a Bernabéu-ban. BTTS és Over 2.5 várható.",
     """## A meccs adatai
- **Időpont**: 2026.05.20. 21:00
- **Helyszín**: Santiago Bernabéu
- **Tét**: La Liga 35. forduló, bajnoki cím döntő

## Formaelemzés
- **Real Madrid**: hazai pályán **15/17 utolsó meccsen nyert**, 2.8 gól/meccs átlag
- **Barcelona**: idegenben **9 győzelem 14 meccsen**, 2.1 gól átlag

## Sérültek
- Real: Vinicius **kétséges** (boka)
- Barca: Lewandowski **fitt**, Pedri **vissza**

## Tipp
🎯 **BTTS + Over 2.5 @ 1.85** (BetScore)  
🎯 **Bellingham anytime goalscorer @ 2.20**  
🎯 **Tét javaslat**: bankroll 3% (Kelly fél)

## Indoklás
Az utolsó **6 El Clásico mind BTTS** volt, és **5/6-ban 3+ gól** esett. A Bernabéu-ban Carlo Ancelotti **támadó felállást** szokott választani.

⚠️ **18+ Felelős játék!** Csak akkor fogadj, ha megengedheted magadnak a veszteséget.""",
     "https://images.unsplash.com/photo-1551958219-acbc608c6377?w=800", True, 4, ["foci", "tipp", "la liga"], 234),

    ("napi-tipp-manchester-city-liverpool-2026-05-19", "Manchester City – Liverpool Premier League Tipp", "tip", "foci",
     "Csúcsmeccs az Etihad Stadiumban. Over 2.5 és Salah anytime tipp.",
     """## A meccs
- **Időpont**: 2026.05.19. 17:30
- **Helyszín**: Etihad Stadium
- **Tét**: Premier League dobogóharc

## Formaelemzés
- **Manchester City**: 7/8 hazai nyerés, Haaland **6 gól** utolsó 4 meccsén
- **Liverpool**: idegenben **5 győzelem 7-ből**, Salah forma kiváló

## Tipp
🎯 **Over 2.5 gól @ 1.65**  
🎯 **Salah anytime goalscorer @ 2.30**  
🎯 **Haaland 1+ gól @ 1.95**

## Statisztika
Az utolsó **5 City-Liverpool meccsből 4-ben** 3+ gól esett. Mindkét csapat támad, kevés a defenzív taktika.""",
     "https://images.unsplash.com/photo-1518604666860-9ed391f76460?w=800", False, 4, ["foci", "tipp", "premier league"], 189),

    # ÚTMUTATÓK
    ("hogyan-valassz-online-kaszinot", "Hogyan Válassz Online Kaszinót Magyarországon 2026-ban?", "guide", "alap",
     "A 8 legfontosabb kritérium, amit ELLENŐRIZNED kell, mielőtt regisztrálsz egy online kaszinóba.",
     """## 8 kritérium egy megbízható magyar online kaszinóhoz

### 1. Licenc ⭐⭐⭐
- **MGA Málta** = legmegbízhatóbb
- **Curaçao** = elfogadható
- **UKGC** = szigorú szabályok
- ❌ **Licenc nélküli** = SOHA

### 2. Magyar nyelvű ügyfélszolgálat
24/7 chat, magyar oldal, magyar bónuszfeltételek.

### 3. Magyar fizetési módok
- ✅ Bankkártya (Visa, Mastercard)
- ✅ Revolut, OTP SimplePay, Barion
- ✅ Banki átutalás
- ✅ Skrill, Neteller (e-wallet)
- ⚡ Crypto (BTC, ETH, USDT) – instant kifizetés

### 4. Bónusz tisztességes feltételekkel
- Wagering **max 35x**
- Lejárati idő **min 14 nap**
- Max bet **legalább 5-10 EUR**

### 5. Gyors kifizetés
- Crypto: **azonnali**
- E-wallet: **1-12 óra**
- Bankkártya/átutalás: **1-3 nap**

### 6. Magas RTP játékok
A legjobb kaszinók 96%+ RTP slotokat kínálnak (Pragmatic Play, NetEnt, Hacksaw).

### 7. Mobil élmény
Reszponzív oldal vagy natív app (iOS/Android).

### 8. Felelős játék központ
Önkizárás, betéti limit, GamCare/Gambling Therapy linkek.

## A BonuszVadász Top Toplistája

[Itt találod](/kaszinok) az általunk személyesen tesztelt **TOP 15 magyar online kaszinót**, minden kritérium szerint értékelve.""",
     "https://images.unsplash.com/photo-1551214012-84f95e060dee?w=800", True, 6, ["útmutató", "kezdő"], 1245),
]

for (slug, title, cat, subcat, excerpt, content, image, featured, mins, tags, views) in _articles_data:
    ARTICLES.append({
        "id": _id(),
        "slug": slug,
        "title": title,
        "excerpt": excerpt,
        "content": content,
        "category": cat,
        "subcategory": subcat,
        "image_url": image,
        "author": "BonuszVadász Csapat",
        "reading_minutes": mins,
        "tags": tags,
        "views": views,
        "is_featured": featured,
        "published_at": _now(),
    })
