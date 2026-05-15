import { Link } from "react-router-dom";
import { Crown, Warning } from "@phosphor-icons/react";
import NewsletterForm from "./NewsletterForm";

export default function Footer() {
  return (
    <footer className="bg-bg-deep border-t border-white/5 mt-32" data-testid="footer">
      <div className="container-app py-20">
        <NewsletterForm source="footer" />

        <div className="grid grid-cols-2 md:grid-cols-4 gap-8 mt-20 mb-12">
          <div>
            <div className="flex items-center gap-2 mb-4">
              <Crown weight="duotone" className="w-6 h-6 text-gold" />
              <span className="font-display text-xl gold-text">BonuszVadász</span>
            </div>
            <p className="text-zinc-500 text-sm leading-relaxed">
              Magyarország legjobb online kaszinó és sportfogadási affiliate portálja. Tesztelt, megbízható ajánlások 2026.
            </p>
          </div>

          <div>
            <h4 className="font-display text-lg text-gold mb-4">Kaszinó</h4>
            <ul className="space-y-2 text-sm text-zinc-400">
              <li><Link to="/kaszinok" className="hover:text-gold">Top kaszinók</Link></li>
              <li><Link to="/bonuszok" className="hover:text-gold">Bónuszok</Link></li>
              <li><Link to="/bonuszok?type=no_deposit" className="hover:text-gold">No-deposit bónuszok</Link></li>
              <li><Link to="/utmutatok" className="hover:text-gold">Útmutatók</Link></li>
              <li><Link to="/kviz" className="hover:text-gold">Kaszinó Quiz</Link></li>
            </ul>
          </div>

          <div>
            <h4 className="font-display text-lg text-gold mb-4">Sportfogadás</h4>
            <ul className="space-y-2 text-sm text-zinc-400">
              <li><Link to="/sportfogadas" className="hover:text-gold">Fogadóirodák</Link></li>
              <li><Link to="/strategiak" className="hover:text-gold">Stratégiák</Link></li>
              <li><Link to="/tippek" className="hover:text-gold">Napi tippek</Link></li>
              <li><Link to="/kalkulatorok" className="hover:text-gold">Kalkulátorok</Link></li>
            </ul>
          </div>

          <div>
            <h4 className="font-display text-lg text-gold mb-4">Rólunk</h4>
            <ul className="space-y-2 text-sm text-zinc-400">
              <li><Link to="/ai-tanacsado" className="hover:text-gold">AI Tanácsadó</Link></li>
              <li><Link to="/felelos-jatek" className="hover:text-gold">Felelős játék</Link></li>
              <li><a href="#" className="hover:text-gold">Adatvédelem</a></li>
              <li><a href="#" className="hover:text-gold">ÁSZF</a></li>
            </ul>
          </div>
        </div>

        <div className="border-t border-white/5 pt-8 flex flex-col md:flex-row items-center justify-between gap-4">
          <div className="flex items-center gap-3 text-sm text-zinc-500">
            <span className="inline-flex items-center justify-center w-10 h-10 rounded-full border-2 border-red-500 text-red-500 font-bold">18+</span>
            <span>Kizárólag 18 éven felülieknek! Játssz felelősen.</span>
          </div>
          <div className="flex items-center gap-4 text-xs text-zinc-500">
            <a href="https://www.gambleaware.org/" target="_blank" rel="noopener noreferrer" className="hover:text-gold">GambleAware</a>
            <a href="https://www.gamcare.org.uk/" target="_blank" rel="noopener noreferrer" className="hover:text-gold">GamCare</a>
            <a href="https://www.gamblingtherapy.org/" target="_blank" rel="noopener noreferrer" className="hover:text-gold">Gambling Therapy</a>
          </div>
        </div>

        <div className="text-center text-xs text-zinc-600 mt-8 leading-relaxed max-w-3xl mx-auto">
          A BonuszVadász egy független affiliate portál. Tartalmunk affiliate linkeket tartalmaz: regisztráció vagy befizetés esetén jutalékot kaphatunk. Kizárólag licencelt operátorokat ajánlunk. © 2026 BonuszVadász – Minden jog fenntartva.
        </div>
      </div>
    </footer>
  );
}
