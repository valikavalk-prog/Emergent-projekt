import { useState, useEffect } from "react";
import { Copy, Check, Clock, Gift, Sparkle } from "@phosphor-icons/react";
import { toast } from "sonner";
import api from "@/lib/api";

function Countdown({ targetIso }) {
  const [now, setNow] = useState(Date.now());
  useEffect(() => {
    const t = setInterval(() => setNow(Date.now()), 60000);
    return () => clearInterval(t);
  }, []);

  if (!targetIso) return null;
  const diff = new Date(targetIso).getTime() - now;
  if (diff <= 0) return <span className="text-red-400">Lejárt</span>;
  const days = Math.floor(diff / (1000 * 60 * 60 * 24));
  const hours = Math.floor((diff / (1000 * 60 * 60)) % 24);
  return (
    <span className="font-mono text-xs">
      {days}n {hours}ó
    </span>
  );
}

const typeLabels = {
  welcome: "Üdvözlő bónusz",
  no_deposit: "Befizetés nélküli",
  free_spins: "Ingyen pörgetés",
  cashback: "Cashback",
  reload: "Reload bónusz",
  vip: "VIP",
};

export default function BonusCard({ bonus }) {
  const [copied, setCopied] = useState(false);

  const copy = () => {
    if (!bonus.promo_code) return;
    navigator.clipboard.writeText(bonus.promo_code);
    setCopied(true);
    toast.success(`Kód másolva: ${bonus.promo_code}`);
    setTimeout(() => setCopied(false), 2000);
  };

  const claim = async () => {
    try {
      await api.post("/track/click", {
        casino_id: bonus.casino_id,
        casino_name: bonus.casino_name,
        source: "bonus-card",
      });
    } catch (e) {}
    window.open(bonus.affiliate_url || "#", "_blank", "noopener,noreferrer");
  };

  return (
    <div className="glass rounded-xl overflow-hidden border-t-2 border-t-gold card-hover" data-testid={`bonus-card-${bonus.id}`}>
      <div className="p-5">
        <div className="flex items-start justify-between gap-2 mb-2">
          <div className="flex items-center gap-2">
            <Gift weight="duotone" className="w-5 h-5 text-gold" />
            <span className="text-xs uppercase tracking-wider text-gold/80">{typeLabels[bonus.type] || bonus.type}</span>
          </div>
          <div className="flex gap-1">
            {bonus.is_exclusive && <span className="bg-burgundy text-gold text-[10px] font-bold uppercase px-1.5 py-0.5 rounded">Exkluzív</span>}
            {bonus.is_new && <span className="badge-pulse bg-gold text-bg-deep text-[10px] font-bold uppercase px-1.5 py-0.5 rounded">Új</span>}
          </div>
        </div>

        <h3 className="font-display text-lg text-white mb-1">{bonus.casino_name}</h3>
        <div className="font-display text-xl text-gold mb-3 min-h-[3rem]">{bonus.amount_text}</div>

        <div className="space-y-1.5 text-xs text-zinc-400 mb-4">
          <div className="flex justify-between"><span>Wagering:</span><span className="font-mono text-zinc-200">{bonus.wagering}x</span></div>
          {bonus.max_cashout_huf && (
            <div className="flex justify-between"><span>Max kiutalás:</span><span className="font-mono text-zinc-200">{bonus.max_cashout_huf.toLocaleString("hu-HU")} Ft</span></div>
          )}
          {bonus.min_deposit_huf && (
            <div className="flex justify-between"><span>Min befizetés:</span><span className="font-mono text-zinc-200">{bonus.min_deposit_huf.toLocaleString("hu-HU")} Ft</span></div>
          )}
          <div className="flex justify-between items-center">
            <span><Clock weight="duotone" className="w-3 h-3 inline mr-1" /> Lejár:</span>
            <Countdown targetIso={bonus.expires_at} />
          </div>
        </div>

        {bonus.promo_code && (
          <button
            onClick={copy}
            className="w-full mb-2 px-3 py-2 bg-bg-base border border-dashed border-gold/40 hover:border-gold rounded-lg flex items-center justify-between gap-2 transition-colors group"
            data-testid={`bonus-code-${bonus.id}`}
          >
            <span className="text-xs text-zinc-500">Promóciós kód:</span>
            <span className="font-mono font-semibold text-gold flex items-center gap-2">
              {bonus.promo_code}
              {copied ? <Check weight="bold" className="w-4 h-4 text-green-400" /> : <Copy weight="bold" className="w-4 h-4 opacity-50 group-hover:opacity-100" />}
            </span>
          </button>
        )}

        <button onClick={claim} className="btn-gold w-full" data-testid={`bonus-claim-${bonus.id}`}>
          <Sparkle weight="fill" className="w-4 h-4 inline mr-1" /> Igényelem
        </button>
      </div>
    </div>
  );
}
