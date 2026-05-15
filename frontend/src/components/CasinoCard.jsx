import { Link } from "react-router-dom";
import { Star, Clock, ShieldCheck, Lightning, Crown, Sparkle } from "@phosphor-icons/react";
import api from "@/lib/api";

export default function CasinoCard({ casino, rank }) {
  const handleClick = async (source) => {
    try {
      await api.post("/track/click", {
        casino_id: casino.id,
        casino_name: casino.name,
        source,
      });
    } catch (e) { /* ignore */ }
    window.open(casino.affiliate_url || "#", "_blank", "noopener,noreferrer");
  };

  const rankClass =
    rank === 1 ? "rank-1" : rank === 2 ? "rank-2" : rank === 3 ? "rank-3" : "rank-other";

  return (
    <div className="glass rounded-xl p-5 md:p-6 card-hover" data-testid={`casino-card-${casino.slug}`}>
      <div className="flex flex-col md:flex-row md:items-center gap-4 md:gap-6">
        {/* Rank */}
        {rank && (
          <div className={`rank-badge ${rankClass} flex-shrink-0`} data-testid={`casino-rank-${casino.slug}`}>
            {rank}
          </div>
        )}

        {/* Logo */}
        <div className="flex-shrink-0 w-full md:w-32 h-20 bg-bg-base rounded-lg overflow-hidden flex items-center justify-center">
          {casino.logo_url ? (
            <img src={casino.logo_url} alt={casino.name} className="w-full h-full object-cover" />
          ) : (
            <Crown weight="duotone" className="w-10 h-10 text-gold/40" />
          )}
        </div>

        {/* Info */}
        <div className="flex-1 min-w-0">
          <div className="flex flex-wrap items-center gap-2 mb-1">
            <h3 className="font-display text-xl md:text-2xl text-white">{casino.name}</h3>
            {casino.is_new && <span className="badge-pulse bg-burgundy text-gold text-xs font-bold uppercase px-2 py-0.5 rounded">Új</span>}
            {casino.is_hot && <span className="badge-pulse bg-gold text-bg-deep text-xs font-bold uppercase px-2 py-0.5 rounded">HOT</span>}
            {casino.is_exclusive && <span className="bg-gradient-to-r from-gold to-burgundy text-white text-xs font-bold uppercase px-2 py-0.5 rounded">Exkluzív</span>}
            {casino.is_crypto && <span className="border border-gold/40 text-gold text-xs font-medium px-2 py-0.5 rounded">Crypto</span>}
          </div>
          <p className="text-sm text-zinc-400 line-clamp-1">{casino.description}</p>
          <div className="flex flex-wrap gap-4 mt-3 text-sm">
            <div className="flex items-center gap-1.5 text-zinc-300">
              <Star weight="fill" className="w-4 h-4 text-gold" />
              <span className="font-mono font-semibold">{casino.rating.toFixed(1)}</span>
            </div>
            <div className="flex items-center gap-1.5 text-zinc-300">
              <Clock weight="duotone" className="w-4 h-4 text-gold" />
              <span>{casino.payout_time}</span>
            </div>
            <div className="flex items-center gap-1.5 text-zinc-300">
              <ShieldCheck weight="duotone" className="w-4 h-4 text-gold" />
              <span className="text-xs">{casino.license}</span>
            </div>
            <div className="flex items-center gap-1.5 text-zinc-300">
              <Lightning weight="duotone" className="w-4 h-4 text-gold" />
              <span className="font-mono text-xs">RTP {casino.rtp}%</span>
            </div>
          </div>
        </div>

        {/* Bonus + CTA */}
        <div className="flex-shrink-0 md:w-72 text-center md:text-right">
          <div className="flex items-center justify-center md:justify-end gap-1 mb-1 text-xs uppercase tracking-widest text-gold/80">
            <Sparkle weight="fill" className="w-3 h-3" /> Üdvözlő Bónusz
          </div>
          <div className="font-display text-lg md:text-xl text-white leading-tight mb-3">{casino.welcome_bonus}</div>
          <div className="flex flex-col sm:flex-row md:flex-col gap-2">
            <button
              onClick={() => handleClick("casino-card-cta")}
              className="btn-gold w-full"
              data-testid={`casino-cta-${casino.slug}`}
            >
              JÁTSSZ MOST
            </button>
            <Link
              to={`/kaszino/${casino.slug}`}
              className="btn-ghost w-full text-center text-sm"
              data-testid={`casino-review-${casino.slug}`}
            >
              Részletes elemzés
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
}
