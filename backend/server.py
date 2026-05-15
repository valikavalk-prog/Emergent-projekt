"""BonuszVadász - Hungarian Casino & Sports Betting Affiliate Backend"""
from fastapi import FastAPI, APIRouter, HTTPException, Depends, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic import BaseModel, Field, EmailStr, ConfigDict
from typing import List, Optional, Literal
from datetime import datetime, timezone, timedelta
from pathlib import Path
import os, uuid, logging, bcrypt, jwt, asyncio
from emergentintegrations.llm.chat import LlmChat, UserMessage

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

JWT_SECRET = os.environ['JWT_SECRET']
JWT_ALGORITHM = os.environ.get('JWT_ALGORITHM', 'HS256')
EMERGENT_LLM_KEY = os.environ['EMERGENT_LLM_KEY']

app = FastAPI(title="BonuszVadász API")
api = APIRouter(prefix="/api")
security = HTTPBearer(auto_error=False)

# ===================== MODELS =====================
def now_iso(): return datetime.now(timezone.utc).isoformat()

class User(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: str
    name: str
    role: Literal["user", "admin"] = "user"
    points: int = 0
    badges: List[str] = []
    created_at: str = Field(default_factory=now_iso)

class UserRegister(BaseModel):
    email: EmailStr
    password: str
    name: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Casino(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    slug: str
    name: str
    logo_url: str = ""
    affiliate_url: str = ""
    rating: float = 0.0
    welcome_bonus: str = ""
    free_spins: int = 0
    min_deposit: int = 0
    payout_time: str = ""
    license: str = ""
    languages: List[str] = ["Magyar"]
    payment_methods: List[str] = []
    game_providers: List[str] = []
    pros: List[str] = []
    cons: List[str] = []
    description: str = ""
    full_review: str = ""
    is_new: bool = False
    is_hot: bool = False
    is_exclusive: bool = False
    is_crypto: bool = False
    has_live_casino: bool = True
    has_sports: bool = False
    rank: int = 99
    rtp: float = 96.0
    created_at: str = Field(default_factory=now_iso)

class Bonus(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    casino_id: str
    casino_name: str = ""
    casino_logo: str = ""
    type: Literal["welcome", "no_deposit", "free_spins", "cashback", "reload", "vip"] = "welcome"
    title: str
    amount_text: str  # "100% akár 150.000 Ft + 200 IP"
    promo_code: Optional[str] = None
    wagering: int = 30  # 30x
    max_cashout_huf: Optional[int] = None
    min_deposit_huf: Optional[int] = None
    valid_days: int = 30
    expires_at: Optional[str] = None
    description: str = ""
    affiliate_url: str = ""
    is_exclusive: bool = False
    is_new: bool = False
    created_at: str = Field(default_factory=now_iso)

class Sportsbook(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    slug: str
    name: str
    logo_url: str = ""
    affiliate_url: str = ""
    rating: float = 0.0
    welcome_bonus: str = ""
    payout_percent: float = 95.0
    margin_percent: float = 5.0
    sports_count: int = 30
    live_betting: bool = True
    live_streaming: bool = False
    has_app: bool = False
    languages: List[str] = ["Magyar"]
    payment_methods: List[str] = []
    license: str = ""
    pros: List[str] = []
    cons: List[str] = []
    description: str = ""
    rank: int = 99
    is_new: bool = False
    is_hot: bool = False
    created_at: str = Field(default_factory=now_iso)

class Article(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    slug: str
    title: str
    excerpt: str = ""
    content: str = ""
    category: Literal["strategy", "casino_guide", "tip", "news", "guide"] = "strategy"
    subcategory: str = ""  # foci, blackjack, etc
    image_url: str = ""
    author: str = "BonuszVadász Csapat"
    reading_minutes: int = 5
    tags: List[str] = []
    views: int = 0
    is_featured: bool = False
    published_at: str = Field(default_factory=now_iso)

class Review(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    casino_id: str
    user_id: str
    user_name: str = ""
    rating: int  # 1-5
    title: str = ""
    body: str
    created_at: str = Field(default_factory=now_iso)

class Subscriber(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: str
    source: str = "homepage"
    subscribed_at: str = Field(default_factory=now_iso)
    is_active: bool = True

class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    text: str

class ChatRequest(BaseModel):
    session_id: str
    message: str
    history: List[ChatMessage] = []

class QuizSubmission(BaseModel):
    preferences: dict  # game_type, budget, payment_method, experience

# ===================== AUTH HELPERS =====================
def hash_password(pwd: str) -> str:
    return bcrypt.hashpw(pwd.encode(), bcrypt.gensalt()).decode()

def verify_password(pwd: str, hashed: str) -> bool:
    try:
        return bcrypt.checkpw(pwd.encode(), hashed.encode())
    except Exception:
        return False

def create_token(user_id: str, role: str) -> str:
    payload = {
        "sub": user_id,
        "role": role,
        "exp": datetime.now(timezone.utc) + timedelta(days=30),
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

async def get_current_user(creds: Optional[HTTPAuthorizationCredentials] = Depends(security)) -> Optional[dict]:
    if not creds:
        return None
    try:
        payload = jwt.decode(creds.credentials, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        user = await db.users.find_one({"id": payload["sub"]}, {"_id": 0, "password": 0})
        return user
    except Exception:
        return None

async def require_user(user: Optional[dict] = Depends(get_current_user)) -> dict:
    if not user:
        raise HTTPException(401, "Bejelentkezés szükséges")
    return user

async def require_admin(user: dict = Depends(require_user)) -> dict:
    if user.get("role") != "admin":
        raise HTTPException(403, "Admin jogosultság szükséges")
    return user

# ===================== AUTH ENDPOINTS =====================
@api.post("/auth/register")
async def register(data: UserRegister):
    existing = await db.users.find_one({"email": data.email.lower()})
    if existing:
        raise HTTPException(400, "Ez az email már regisztrálva van")
    user = User(email=data.email.lower(), name=data.name)
    doc = user.model_dump()
    doc["password"] = hash_password(data.password)
    await db.users.insert_one(doc)
    token = create_token(user.id, user.role)
    return {"token": token, "user": user.model_dump()}

@api.post("/auth/login")
async def login(data: UserLogin):
    user_doc = await db.users.find_one({"email": data.email.lower()})
    if not user_doc or not verify_password(data.password, user_doc.get("password", "")):
        raise HTTPException(401, "Hibás email vagy jelszó")
    user_doc.pop("_id", None)
    user_doc.pop("password", None)
    token = create_token(user_doc["id"], user_doc.get("role", "user"))
    return {"token": token, "user": user_doc}

@api.get("/auth/me")
async def me(user: dict = Depends(require_user)):
    return user

# ===================== CASINOS =====================
@api.get("/casinos")
async def list_casinos(
    crypto: Optional[bool] = None,
    has_sports: Optional[bool] = None,
    new_only: Optional[bool] = None,
    limit: int = 100
):
    q = {}
    if crypto is not None: q["is_crypto"] = crypto
    if has_sports is not None: q["has_sports"] = has_sports
    if new_only: q["is_new"] = True
    casinos = await db.casinos.find(q, {"_id": 0}).sort("rank", 1).to_list(limit)
    return casinos

@api.get("/casinos/{slug}")
async def get_casino(slug: str):
    casino = await db.casinos.find_one({"slug": slug}, {"_id": 0})
    if not casino:
        raise HTTPException(404, "Kaszinó nem található")
    # Get bonuses + reviews
    bonuses = await db.bonuses.find({"casino_id": casino["id"]}, {"_id": 0}).to_list(20)
    reviews = await db.reviews.find({"casino_id": casino["id"]}, {"_id": 0}).sort("created_at", -1).to_list(50)
    return {"casino": casino, "bonuses": bonuses, "reviews": reviews}

@api.post("/casinos")
async def create_casino(c: Casino, _: dict = Depends(require_admin)):
    doc = c.model_dump()
    await db.casinos.insert_one(doc)
    doc.pop("_id", None)
    return doc

@api.put("/casinos/{cid}")
async def update_casino(cid: str, c: Casino, _: dict = Depends(require_admin)):
    doc = c.model_dump()
    doc.pop("id", None)
    await db.casinos.update_one({"id": cid}, {"$set": doc})
    updated = await db.casinos.find_one({"id": cid}, {"_id": 0})
    return updated

@api.delete("/casinos/{cid}")
async def delete_casino(cid: str, _: dict = Depends(require_admin)):
    await db.casinos.delete_one({"id": cid})
    return {"ok": True}

# ===================== BONUSES =====================
@api.get("/bonuses")
async def list_bonuses(type: Optional[str] = None, limit: int = 100):
    q = {}
    if type: q["type"] = type
    bonuses = await db.bonuses.find(q, {"_id": 0}).sort("created_at", -1).to_list(limit)
    return bonuses

@api.post("/bonuses")
async def create_bonus(b: Bonus, _: dict = Depends(require_admin)):
    doc = b.model_dump()
    await db.bonuses.insert_one(doc)
    doc.pop("_id", None)
    return doc

@api.delete("/bonuses/{bid}")
async def delete_bonus(bid: str, _: dict = Depends(require_admin)):
    await db.bonuses.delete_one({"id": bid})
    return {"ok": True}

# ===================== SPORTSBOOKS =====================
@api.get("/sportsbooks")
async def list_sportsbooks(limit: int = 100):
    sbs = await db.sportsbooks.find({}, {"_id": 0}).sort("rank", 1).to_list(limit)
    return sbs

@api.get("/sportsbooks/{slug}")
async def get_sportsbook(slug: str):
    sb = await db.sportsbooks.find_one({"slug": slug}, {"_id": 0})
    if not sb:
        raise HTTPException(404, "Fogadóiroda nem található")
    return sb

@api.post("/sportsbooks")
async def create_sportsbook(sb: Sportsbook, _: dict = Depends(require_admin)):
    doc = sb.model_dump()
    await db.sportsbooks.insert_one(doc)
    doc.pop("_id", None)
    return doc

# ===================== ARTICLES =====================
@api.get("/articles")
async def list_articles(category: Optional[str] = None, subcategory: Optional[str] = None, featured: Optional[bool] = None, limit: int = 100):
    q = {}
    if category: q["category"] = category
    if subcategory: q["subcategory"] = subcategory
    if featured: q["is_featured"] = True
    items = await db.articles.find(q, {"_id": 0}).sort("published_at", -1).to_list(limit)
    return items

@api.get("/articles/{slug}")
async def get_article(slug: str):
    a = await db.articles.find_one({"slug": slug}, {"_id": 0})
    if not a:
        raise HTTPException(404, "Cikk nem található")
    await db.articles.update_one({"slug": slug}, {"$inc": {"views": 1}})
    return a

@api.post("/articles")
async def create_article(a: Article, _: dict = Depends(require_admin)):
    doc = a.model_dump()
    await db.articles.insert_one(doc)
    doc.pop("_id", None)
    return doc

@api.delete("/articles/{aid}")
async def delete_article(aid: str, _: dict = Depends(require_admin)):
    await db.articles.delete_one({"id": aid})
    return {"ok": True}

# ===================== REVIEWS =====================
@api.post("/reviews")
async def post_review(r: Review, user: dict = Depends(require_user)):
    r.user_id = user["id"]
    r.user_name = user["name"]
    doc = r.model_dump()
    await db.reviews.insert_one(doc)
    # Award points
    await db.users.update_one({"id": user["id"]}, {"$inc": {"points": 25}})
    doc.pop("_id", None)
    return doc

@api.get("/reviews/casino/{cid}")
async def list_reviews(cid: str):
    items = await db.reviews.find({"casino_id": cid}, {"_id": 0}).sort("created_at", -1).to_list(100)
    return items

# ===================== NEWSLETTER =====================
@api.post("/newsletter/subscribe")
async def subscribe(data: dict):
    email = (data.get("email") or "").lower().strip()
    source = data.get("source", "homepage")
    if not email or "@" not in email:
        raise HTTPException(400, "Érvényes email szükséges")
    existing = await db.subscribers.find_one({"email": email})
    if existing:
        return {"ok": True, "message": "Már fel vagy iratkozva"}
    sub = Subscriber(email=email, source=source)
    await db.subscribers.insert_one(sub.model_dump())
    return {"ok": True, "message": "Sikeres feliratkozás! Hamarosan kapsz tőlünk exkluzív bónuszokat."}

@api.get("/newsletter/subscribers")
async def list_subscribers(_: dict = Depends(require_admin)):
    subs = await db.subscribers.find({}, {"_id": 0}).sort("subscribed_at", -1).to_list(10000)
    return subs

# ===================== AFFILIATE TRACKING =====================
@api.post("/track/click")
async def track_click(data: dict):
    doc = {
        "id": str(uuid.uuid4()),
        "casino_id": data.get("casino_id"),
        "casino_name": data.get("casino_name"),
        "source": data.get("source", "unknown"),
        "user_id": data.get("user_id"),
        "clicked_at": now_iso(),
    }
    await db.clicks.insert_one(doc)
    return {"ok": True}

@api.get("/admin/clicks")
async def list_clicks(_: dict = Depends(require_admin)):
    items = await db.clicks.find({}, {"_id": 0}).sort("clicked_at", -1).to_list(5000)
    return items

# ===================== AI CHATBOT =====================
@api.post("/ai/chat")
async def ai_chat(req: ChatRequest):
    # Build context from top casinos
    top_casinos = await db.casinos.find({}, {"_id": 0}).sort("rank", 1).limit(10).to_list(10)
    casino_context = "\n".join([
        f"- {c['name']}: bónusz: {c.get('welcome_bonus','')}, kifizetés: {c.get('payout_time','')}, licenc: {c.get('license','')}, kripto: {'igen' if c.get('is_crypto') else 'nem'}, rang: {c.get('rank',99)}"
        for c in top_casinos
    ])

    system_msg = f"""Te a BonuszVadász AI tanácsadója vagy – a legjobb magyar kaszinó és sportfogadási affiliate portál személyes asszisztense.

FELADATOD: Segítsd a magyar játékosokat a számukra ideális online kaszinó és bónusz kiválasztásában. Légy barátságos, profi, magyarul beszélj.

ELÉRHETŐ KASZINÓK A TOP 10-BŐL:
{casino_context}

SZABÁLYOK:
- Mindig magyarul válaszolj.
- Kérdezd ki a játékostól: játéktípus (slot/élő kaszinó/sport/póker), költségkeret, fizetési mód, tapasztalat.
- 2-3 kérdés után javasolj 2-3 konkrét kaszinót a fenti listából, INDOKLÁSSAL.
- Mindig említsd meg a 18+ felelős játék figyelmeztetést.
- Ne adj garanciát nyereményre.
- Légy rövid, lényegre törő (max 3-4 mondat per válasz)."""

    try:
        chat = LlmChat(
            api_key=EMERGENT_LLM_KEY,
            session_id=req.session_id,
            system_message=system_msg,
        ).with_model("anthropic", "claude-sonnet-4-5-20250929")

        # Add history context if present
        full_text = req.message
        if req.history:
            history_text = "\n".join([f"{m.role}: {m.text}" for m in req.history[-6:]])
            full_text = f"Korábbi beszélgetés:\n{history_text}\n\nÚj kérdés: {req.message}"

        msg = UserMessage(text=full_text)
        response = await chat.send_message(msg)

        # Save chat
        await db.chats.insert_one({
            "id": str(uuid.uuid4()),
            "session_id": req.session_id,
            "user_text": req.message,
            "assistant_text": str(response),
            "created_at": now_iso(),
        })

        return {"response": str(response)}
    except Exception as e:
        logging.exception("AI chat error")
        return {"response": "Sajnos most nem érem el az AI asszisztenst. Próbáld meg újra egy perc múlva, vagy nézd meg a kaszinó toplistánkat!", "error": str(e)}

@api.post("/ai/quiz-match")
async def quiz_match(q: QuizSubmission):
    """Match user preferences to top casinos using AI"""
    top_casinos = await db.casinos.find({}, {"_id": 0}).sort("rank", 1).limit(15).to_list(15)
    casino_list = "\n".join([
        f"ID:{c['slug']} | {c['name']} | bónusz:{c.get('welcome_bonus','')} | kifizetés:{c.get('payout_time','')} | kripto:{c.get('is_crypto')} | sport:{c.get('has_sports')}"
        for c in top_casinos
    ])

    prefs = q.preferences
    prompt = f"""A felhasználó preferenciái:
- Játéktípus: {prefs.get('game_type','akármi')}
- Költségkeret HUF: {prefs.get('budget','közepes')}
- Fizetési mód: {prefs.get('payment','akármi')}
- Tapasztalat: {prefs.get('experience','kezdő')}
- Kripto: {prefs.get('crypto','nem fontos')}

Kaszinók:
{casino_list}

Válassz a fenti listáról a felhasználónak 3 legjobban illő kaszinót. Csak a kaszinó slug-okat add vissza vesszővel elválasztva, indoklás nélkül. Példa: zoccer,betscore,parimatch"""

    try:
        chat = LlmChat(
            api_key=EMERGENT_LLM_KEY,
            session_id=f"quiz-{uuid.uuid4()}",
            system_message="Te egy kaszinó-ajánló rendszer vagy. Pontos, tömör válaszokat adsz.",
        ).with_model("anthropic", "claude-sonnet-4-5-20250929")
        response = await chat.send_message(UserMessage(text=prompt))
        slugs = [s.strip() for s in str(response).split(",")[:3] if s.strip()]
        matched = []
        for slug in slugs:
            c = await db.casinos.find_one({"slug": slug}, {"_id": 0})
            if c:
                matched.append(c)
        if not matched:
            matched = top_casinos[:3]
        return {"matches": matched}
    except Exception as e:
        logging.exception("Quiz match error")
        return {"matches": top_casinos[:3], "error": str(e)}

# ===================== STATS =====================
@api.get("/stats/overview")
async def stats_overview():
    casinos = await db.casinos.count_documents({})
    bonuses = await db.bonuses.count_documents({})
    articles = await db.articles.count_documents({})
    subscribers = await db.subscribers.count_documents({})
    return {
        "casinos": casinos,
        "bonuses": bonuses,
        "articles": articles,
        "subscribers": subscribers,
    }

@api.get("/admin/stats")
async def admin_stats(_: dict = Depends(require_admin)):
    return {
        "casinos": await db.casinos.count_documents({}),
        "bonuses": await db.bonuses.count_documents({}),
        "sportsbooks": await db.sportsbooks.count_documents({}),
        "articles": await db.articles.count_documents({}),
        "users": await db.users.count_documents({}),
        "reviews": await db.reviews.count_documents({}),
        "subscribers": await db.subscribers.count_documents({}),
        "clicks": await db.clicks.count_documents({}),
    }

@api.get("/")
async def root():
    return {"message": "BonuszVadász API", "version": "1.0"}

# ===================== SEED =====================
async def seed_db():
    """Seed initial data if collections are empty"""
    if await db.users.count_documents({}) == 0:
        admin = User(email="admin@bonuszvadasz.hu", name="Admin", role="admin")
        admin_doc = admin.model_dump()
        admin_doc["password"] = hash_password("Vadasz2026!")
        await db.users.insert_one(admin_doc)

        user = User(email="user@bonuszvadasz.hu", name="Teszt Játékos", role="user")
        user_doc = user.model_dump()
        user_doc["password"] = hash_password("Felhasznalo2026!")
        await db.users.insert_one(user_doc)
        logging.info("Seeded admin + test user")

    if await db.casinos.count_documents({}) == 0:
        from seed_data import CASINOS, BONUSES, SPORTSBOOKS, ARTICLES
        if CASINOS:
            await db.casinos.insert_many([c.copy() for c in CASINOS])
        if BONUSES:
            await db.bonuses.insert_many([b.copy() for b in BONUSES])
        if SPORTSBOOKS:
            await db.sportsbooks.insert_many([s.copy() for s in SPORTSBOOKS])
        if ARTICLES:
            await db.articles.insert_many([a.copy() for a in ARTICLES])
        logging.info(f"Seeded {len(CASINOS)} casinos, {len(BONUSES)} bonuses, {len(SPORTSBOOKS)} sportsbooks, {len(ARTICLES)} articles")

app.include_router(api)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(level=logging.INFO)

@app.on_event("startup")
async def startup():
    try:
        await seed_db()
    except Exception:
        logging.exception("Seed error (non-fatal)")

@app.on_event("shutdown")
async def shutdown():
    client.close()
