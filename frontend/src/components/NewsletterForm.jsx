import { useState } from "react";
import api from "@/lib/api";
import { Envelope, Sparkle, CheckCircle } from "@phosphor-icons/react";

export default function NewsletterForm({ source = "homepage", compact = false }) {
  const [email, setEmail] = useState("");
  const [status, setStatus] = useState({ type: "idle", msg: "" });
  const [submitting, setSubmitting] = useState(false);

  const submit = async (e) => {
    e.preventDefault();
    if (!email.includes("@")) {
      setStatus({ type: "error", msg: "Adj meg érvényes email címet!" });
      return;
    }
    setSubmitting(true);
    try {
      const { data } = await api.post("/newsletter/subscribe", { email, source });
      setStatus({ type: "success", msg: data.message || "Sikeres feliratkozás!" });
      setEmail("");
    } catch (err) {
      setStatus({ type: "error", msg: err.response?.data?.detail || "Hiba történt, próbáld újra." });
    } finally {
      setSubmitting(false);
    }
  };

  if (compact) {
    return (
      <form onSubmit={submit} className="flex flex-col sm:flex-row gap-2 max-w-md" data-testid="newsletter-form-compact">
        <input
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          placeholder="email@cim.hu"
          className="flex-1 bg-bg-base border border-white/10 rounded-lg px-4 py-3 text-white placeholder:text-zinc-600 focus:outline-none focus:border-gold focus:ring-1 focus:ring-gold"
          data-testid="newsletter-email-compact"
          required
        />
        <button type="submit" disabled={submitting} className="btn-gold whitespace-nowrap" data-testid="newsletter-submit-compact">
          {submitting ? "..." : "Feliratkozom"}
        </button>
        {status.type !== "idle" && (
          <p className={`text-xs mt-2 ${status.type === "success" ? "text-green-400" : "text-red-400"}`}>
            {status.msg}
          </p>
        )}
      </form>
    );
  }

  return (
    <div
      className="relative overflow-hidden rounded-2xl p-8 md:p-12 noise"
      style={{
        background: "linear-gradient(135deg, rgba(114,47,55,0.85) 0%, rgba(13,13,17,0.95) 70%)",
        border: "1px solid rgba(212,175,55,0.3)",
      }}
      data-testid="newsletter-section"
    >
      <div className="absolute -top-20 -right-20 w-72 h-72 rounded-full" style={{ background: "radial-gradient(circle, rgba(212,175,55,0.18), transparent 70%)" }} />
      <div className="relative grid md:grid-cols-2 gap-8 items-center">
        <div>
          <div className="flex items-center gap-2 mb-3">
            <Sparkle weight="fill" className="w-5 h-5 text-gold" />
            <span className="text-xs uppercase tracking-widest text-gold font-medium">Exkluzív hozzáférés</span>
          </div>
          <h3 className="font-display text-3xl md:text-4xl text-white mb-3">
            Csak a beavatottak tudják, hol vannak a legjobb bónuszok
          </h3>
          <p className="text-zinc-300 leading-relaxed">
            Csatlakozz a BonuszVadász VIP listához – elsőként kapsz prémium kaszinó ajánlatokat, exkluzív bónuszkódokat és napi sportfogadási tippeket emailben.
          </p>
          <ul className="mt-4 space-y-2 text-sm text-zinc-400">
            <li className="flex items-center gap-2"><CheckCircle weight="fill" className="w-4 h-4 text-gold" /> Heti exkluzív bónuszkódok</li>
            <li className="flex items-center gap-2"><CheckCircle weight="fill" className="w-4 h-4 text-gold" /> Napi sportfogadási tippek</li>
            <li className="flex items-center gap-2"><CheckCircle weight="fill" className="w-4 h-4 text-gold" /> Csak BonuszVadász ajánlatok</li>
          </ul>
        </div>

        <form onSubmit={submit} className="space-y-3" data-testid="newsletter-form">
          <div className="relative">
            <Envelope weight="duotone" className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gold" />
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="email@cim.hu"
              required
              className="w-full bg-bg-base/80 backdrop-blur border border-white/10 rounded-lg pl-12 pr-4 py-4 text-white placeholder:text-zinc-500 focus:outline-none focus:border-gold focus:ring-2 focus:ring-gold/40"
              data-testid="newsletter-email"
            />
          </div>
          <button
            type="submit"
            disabled={submitting}
            className="btn-gold w-full py-4 text-base font-semibold"
            data-testid="newsletter-submit"
          >
            {submitting ? "Feliratkozás..." : "Feliratkozom"}
          </button>
          {status.type !== "idle" && (
            <p className={`text-sm ${status.type === "success" ? "text-green-400" : "text-red-400"}`} data-testid="newsletter-status">
              {status.msg}
            </p>
          )}
          <p className="text-xs text-zinc-500 leading-relaxed">
            Elfogadom az Adatvédelmi Tájékoztatót. 18+. Bármikor leiratkozhatsz.
          </p>
        </form>
      </div>
    </div>
  );
}
