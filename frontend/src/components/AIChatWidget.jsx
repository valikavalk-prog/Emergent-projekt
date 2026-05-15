import { useState, useEffect, useRef } from "react";
import { ChatCircleDots, X, PaperPlaneTilt, Sparkle } from "@phosphor-icons/react";
import api from "@/lib/api";

export default function AIChatWidget() {
  const [open, setOpen] = useState(false);
  const [messages, setMessages] = useState([
    { role: "assistant", text: "Szia! 👋 Én a BonuszVadász AI tanácsadója vagyok. Segítsek megtalálni a tökéletes kaszinót vagy bónuszt? Mondd el, mit szeretsz játszani!" }
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const sessionId = useRef(`session-${Date.now()}`);
  const scrollRef = useRef(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages]);

  const send = async () => {
    const text = input.trim();
    if (!text || loading) return;
    setInput("");
    const newMessages = [...messages, { role: "user", text }];
    setMessages(newMessages);
    setLoading(true);
    try {
      const history = newMessages.slice(0, -1).map(m => ({ role: m.role, text: m.text }));
      const { data } = await api.post("/ai/chat", {
        session_id: sessionId.current,
        message: text,
        history,
      });
      setMessages([...newMessages, { role: "assistant", text: data.response }]);
    } catch (e) {
      setMessages([...newMessages, { role: "assistant", text: "Hoppá, valami hiba történt. Próbáld újra egy perc múlva!" }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <button
        onClick={() => setOpen(!open)}
        className="fixed bottom-6 right-6 z-40 w-16 h-16 rounded-full bg-gradient-to-br from-gold to-burgundy text-bg-deep flex items-center justify-center glow-gold hover:scale-110 transition-transform"
        aria-label="AI Tanácsadó"
        data-testid="ai-chat-toggle"
      >
        {open ? <X weight="bold" className="w-7 h-7" /> : <ChatCircleDots weight="fill" className="w-8 h-8" />}
      </button>

      {open && (
        <div
          className="fixed bottom-24 right-6 z-40 w-[calc(100vw-3rem)] sm:w-96 h-[500px] glass-strong rounded-2xl flex flex-col overflow-hidden shadow-2xl border border-gold/30"
          data-testid="ai-chat-window"
        >
          <div className="px-4 py-3 border-b border-white/10 flex items-center gap-2 bg-gradient-to-r from-burgundy/40 to-bg-base">
            <Sparkle weight="fill" className="w-5 h-5 text-gold" />
            <div>
              <div className="font-display text-lg text-white">AI BónuszVadász</div>
              <div className="text-[10px] text-gold/80 uppercase tracking-wider">Powered by Claude</div>
            </div>
          </div>

          <div ref={scrollRef} className="flex-1 overflow-y-auto p-4 space-y-3 text-sm">
            {messages.map((m, i) => (
              <div key={i} className={`flex ${m.role === "user" ? "justify-end" : "justify-start"}`}>
                <div className={`max-w-[85%] rounded-lg px-3 py-2 ${m.role === "user" ? "bg-gold text-bg-deep" : "bg-bg-card text-zinc-200"}`}>
                  {m.text}
                </div>
              </div>
            ))}
            {loading && (
              <div className="flex justify-start">
                <div className="bg-bg-card rounded-lg px-3 py-2 text-zinc-400 text-sm">
                  <span className="inline-block animate-pulse">•••</span>
                </div>
              </div>
            )}
          </div>

          <div className="p-3 border-t border-white/10 flex gap-2">
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && send()}
              placeholder="Kérdezz bármit..."
              className="flex-1 bg-bg-base border border-white/10 rounded-lg px-3 py-2 text-sm text-white placeholder:text-zinc-600 focus:outline-none focus:border-gold"
              data-testid="ai-chat-input"
            />
            <button onClick={send} disabled={loading} className="btn-gold px-3 py-2" data-testid="ai-chat-send">
              <PaperPlaneTilt weight="bold" className="w-4 h-4" />
            </button>
          </div>
        </div>
      )}
    </>
  );
}
