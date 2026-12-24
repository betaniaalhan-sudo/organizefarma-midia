"""Desenha os Papais Noéis fiscais (ilustração original, cores da marca + vermelho do Noel)."""
from pathlib import Path

NAVY, LIME, RED, PELE, BRANCO = "#0F1C52", "#BDE513", "#D7263D", "#F6C9A8", "#FFFFFF"

def noel(prop, olhar=0, chapeu_lado=1):
    hx = 300 if chapeu_lado > 0 else 100
    corpo = f"""
  <ellipse cx="200" cy="432" rx="120" ry="10" fill="#000" opacity=".25"/>
  <rect x="150" y="395" width="40" height="34" rx="8" fill="{NAVY}" stroke="{BRANCO}" stroke-width="3"/>
  <rect x="210" y="395" width="40" height="34" rx="8" fill="{NAVY}" stroke="{BRANCO}" stroke-width="3"/>
  <rect x="118" y="245" width="164" height="165" rx="62" fill="{RED}"/>
  <rect x="118" y="385" width="164" height="22" rx="11" fill="{BRANCO}"/>
  <path d="M138 270 Q200 250 262 270 L262 380 Q200 392 138 380 Z" fill="{LIME}"/>
  <rect x="138" y="352" width="124" height="10" fill="{BRANCO}" opacity=".9"/>
  <text x="200" y="330" font-family="Inter,Arial,sans-serif" font-weight="900" font-size="30" fill="{NAVY}" text-anchor="middle" letter-spacing="2">FISCAL</text>
  <circle cx="200" cy="292" r="7" fill="{NAVY}"/>
  <path d="M120 290 Q85 320 96 352" stroke="{RED}" stroke-width="34" fill="none" stroke-linecap="round"/>
  <path d="M280 290 Q318 310 312 340" stroke="{RED}" stroke-width="34" fill="none" stroke-linecap="round"/>
"""
    cabeca = f"""
  <circle cx="200" cy="172" r="62" fill="{PELE}"/>
  <path d="M132 178 Q130 250 200 296 Q270 250 268 178 Q240 205 200 205 Q160 205 132 178 Z" fill="{BRANCO}"/>
  <ellipse cx="178" cy="203" rx="26" ry="13" fill="{BRANCO}" stroke="#E4E7F2" stroke-width="2"/>
  <ellipse cx="222" cy="203" rx="26" ry="13" fill="{BRANCO}" stroke="#E4E7F2" stroke-width="2"/>
  <path d="M186 226 Q200 238 214 226" stroke="{NAVY}" stroke-width="5" fill="none" stroke-linecap="round"/>
  <circle cx="200" cy="188" r="11" fill="#E8998A"/>
  <circle cx="158" cy="186" r="10" fill="#F2A7A7" opacity=".8"/>
  <circle cx="242" cy="186" r="10" fill="#F2A7A7" opacity=".8"/>
  <circle cx="{180+olhar}" cy="166" r="6.5" fill="{NAVY}"/>
  <circle cx="{220+olhar}" cy="166" r="6.5" fill="{NAVY}"/>
  <path d="M168 152 Q180 146 192 152 M208 152 Q220 146 232 152" stroke="{BRANCO}" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M122 132 Q160 40 {hx} 52 Q250 80 278 132 Z" fill="{RED}"/>
  <circle cx="{hx}" cy="52" r="17" fill="{BRANCO}"/>
  <rect x="114" y="118" width="172" height="32" rx="16" fill="{BRANCO}"/>
"""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 450">{corpo}{cabeca}{prop}</svg>'

luva = lambda x, y: f'<circle cx="{x}" cy="{y}" r="17" fill="{BRANCO}" stroke="#E4E7F2" stroke-width="2"/>'

PRANCHETA = f"""
  <rect x="290" y="250" width="110" height="140" rx="12" fill="#8A5A2B"/>
  <rect x="300" y="268" width="90" height="114" rx="6" fill="{BRANCO}"/>
  <rect x="325" y="242" width="40" height="18" rx="6" fill="{NAVY}"/>
  <path d="M308 292 l7 7 l12 -14 M308 322 l7 7 l12 -14 M308 352 l7 7 l12 -14" stroke="#1E9E4A" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M336 294 h44 M336 324 h44 M336 354 h44" stroke="{NAVY}" stroke-width="5" stroke-linecap="round" opacity=".6"/>
  {luva(312, 340)}{luva(96, 352)}"""

LUPA = f"""
  <path d="M318 336 L352 300" stroke="{NAVY}" stroke-width="14" stroke-linecap="round"/>
  <circle cx="370" cy="270" r="40" fill="#DDF3FF" opacity=".75" stroke="{NAVY}" stroke-width="10"/>
  <text x="370" y="282" font-family="Inter,Arial,sans-serif" font-weight="900" font-size="34" fill="{NAVY}" text-anchor="middle">?</text>
  {luva(312, 340)}
  <rect x="56" y="330" width="62" height="78" rx="6" fill="{BRANCO}" stroke="{NAVY}" stroke-width="3"/>
  <path d="M66 348 h42 M66 362 h42 M66 376 h30" stroke="{NAVY}" stroke-width="4" opacity=".5"/>
  {luva(96, 352)}"""

CALENDARIO = f"""
  <rect x="284" y="236" width="122" height="122" rx="14" fill="{BRANCO}" stroke="{NAVY}" stroke-width="4"/>
  <rect x="284" y="236" width="122" height="32" rx="14" fill="{RED}"/>
  <rect x="284" y="254" width="122" height="14" fill="{RED}"/>
  <circle cx="310" cy="236" r="6" fill="{NAVY}"/><circle cx="380" cy="236" r="6" fill="{NAVY}"/>
  {''.join(f'<rect x="{298+c*26}" y="{280+r*24}" width="16" height="14" rx="3" fill="{NAVY}" opacity=".25"/>' for r in range(3) for c in range(4))}
  <circle cx="358" cy="311" r="16" fill="none" stroke="{RED}" stroke-width="5"/>
  {luva(312, 344)}{luva(96, 352)}"""

FELIZ = f"""
  <rect x="292" y="232" width="100" height="128" rx="8" fill="{BRANCO}" stroke="{NAVY}" stroke-width="4"/>
  <path d="M306 254 h72 M306 270 h72 M306 286 h50" stroke="{NAVY}" stroke-width="5" opacity=".45"/>
  <circle cx="342" cy="324" r="26" fill="{LIME}"/>
  <path d="M330 324 l9 9 l16 -18" stroke="{NAVY}" stroke-width="6" fill="none" stroke-linecap="round"/>
  {luva(312, 340)}
  <path d="M84 340 l0 -26 q0 -10 10 -8 l2 18" fill="{BRANCO}" stroke="#E4E7F2" stroke-width="2"/>
  {luva(96, 352)}
  <path d="M40 120 l6 14 l15 2 l-11 10 l3 15 l-13 -8 l-13 8 l3 -15 l-11 -10 l15 -2 Z" fill="{LIME}"/>
  <path d="M372 110 l4 10 l10 1 l-8 7 l2 10 l-8 -5 l-9 5 l2 -10 l-7 -7 l10 -1 Z" fill="{LIME}"/>"""

pasta = Path(__file__).parent
for nome, prop, olhar, lado in [("noel-1-prancheta", PRANCHETA, 3, 1), ("noel-2-lupa", LUPA, 6, -1),
                                ("noel-3-calendario", CALENDARIO, 5, 1), ("noel-4-feliz", FELIZ, 0, -1)]:
    (pasta / f"{nome}.svg").write_text(noel(prop, olhar, lado), encoding="utf-8")
    print(nome)
