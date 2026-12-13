(function () {
  const D = window.AUAH_DATA;
  const M = window.AUAH_MODELS;

  const fmt = (n) => Number(n).toLocaleString('fr-FR');
  const tagClass = (val) => {
    if (['Investir', 'Auto', 'AUTO', 'Automatique', 'Conserver', 'Replateformer', 'Fait vérifié'].includes(val)) return 'tag-teal';
    if (['Migrer', 'Fichier', 'FICHIER', 'Semi-auto', 'SEMI-AUTO', 'Refondre', 'Racheter', 'Haute', 'Donnée déclarative', 'Estimation financière'].includes(val)) return 'tag-orange';
    if (['Éliminer', 'Manuel', 'MANUEL', 'Retirer', 'Critique', 'Hypothèse à valider'].includes(val)) return 'tag-magenta';
    return 'tag-blue';
  };

  // --- Tabs ---
  let bpmnViewer = null;
  let currentBpmnKey = 'p01';
  let bpmnInitialized = false;

  document.querySelectorAll('.tab-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.tab-btn').forEach((b) => b.classList.remove('active'));
      document.querySelectorAll('.tab-panel').forEach((p) => p.classList.remove('active'));
      btn.classList.add('active');
      document.getElementById('tab-' + btn.dataset.tab).classList.add('active');
      if (btn.dataset.tab === 'models' && !bpmnInitialized) {
        bpmnInitialized = true;
        renderBpmn(currentBpmnKey);
      }
    });
  });

  // --- TAB 1: SYNTHESE ---
  function renderSynthese() {
    const runTotal = D.applications.reduce((s, a) => s + a.cost_kmad, 0);
    const capexTotal = D.lots.reduce((s, l) => s + l.cost_kmad, 0);
    const fm = D.financial_model;
    const cen = fm.cases.central_consolidated;
    const bud = fm.cases.budgetary_strict;
    const manFileCnt = D.flows_as_is.filter((f) => f.mode === 'MANUEL' || f.mode === 'FICHIER').length;
    const ledger = [
      { label: 'Maturité digitale AUAH [Déclaratif]', val: D.brome_benchmark.global_auah + ' / 100', sub: 'Culture : 29/100 (29e/29) | CA propre 2,49 % (~3 %)', cls: 'accent-magenta' },
      { label: 'Portefeuille As-Is [Estimation H-05]', val: D.applications.length + ' applis', sub: fmt(runTotal) + ' kMAD/an Run (' + manFileCnt + '/12 manuels/fichiers)', cls: 'accent-blue' },
      { label: 'Scénario retenu S2 [Proposition]', val: '4,24 / 5', sub: '4,16/5 au test de sensibilité Coût 35 %', cls: 'accent-teal' },
      { label: 'Investissement SDSI [Estimation]', val: fmt(capexTotal) + ' kMAD', sub: '12 lots, 4 vagues (2027–2030), +10 % réserve', cls: 'accent-orange' },
      { label: 'Économie OPEX 4 ans [Modèle Excel]', val: fmt(Math.round(fm.opex_savings_4y_kmad)) + ' kMAD', sub: 'Payback ' + cen.payback_years.toFixed(2).replace('.', ',') + ' ans (cash strict : ' + bud.payback_years.toFixed(2).replace('.', ',') + ' ans)', cls: 'accent-teal' }
    ];
    document.getElementById('kpi-ledger').innerHTML = ledger.map((k) => `
      <div class="ledger-cell">
        <div class="ledger-label">${k.label}</div>
        <div class="ledger-value ${k.cls}">${k.val}</div>
        <div class="ledger-sub">${k.sub}</div>
      </div>
    `).join('');

    // BROME 7 axes
    const bromeHtml = `
      <div class="bar-legend">
        <span><i class="legend-swatch" style="background:var(--cobalt)"></i>AUAH</span>
        <span><i class="legend-swatch" style="background:var(--magenta)"></i>Point critique AUAH (&lt;35)</span>
        <span><i class="legend-swatch" style="background:var(--survey);opacity:.72"></i>Moyenne Réseau 29 AU</span>
      </div>
    ` + D.brome_benchmark.axes.map((ax, i) => {
      const a = D.brome_benchmark.auah[i];
      const n = D.brome_benchmark.network_avg[i];
      return `
        <div class="bar-row">
          <div class="bar-label">${ax}</div>
          <div class="bar-tracks">
            <div class="bar-track"><div class="bar-fill auah ${a < 35 ? 'critical' : ''}" style="width:${a}%"></div></div>
            <div class="bar-track"><div class="bar-fill net" style="width:${n}%"></div></div>
          </div>
          <div class="bar-nums"><strong>${a}</strong> / ${n}</div>
        </div>
      `;
    }).join('');
    document.getElementById('brome-bars').innerHTML = bromeHtml;

    // 5D Maturity
    document.getElementById('maturity-table').innerHTML = `
      <thead><tr><th>Dimension</th><th>As-Is</th><th>Cible 2030</th><th>Écart</th><th>Priorité</th></tr></thead>
      <tbody>${D.maturity_5d.map((m) => {
        const gap = (m.to_be - m.as_is).toFixed(1);
        const prio = (gap * m.criticality).toFixed(1);
        return `<tr>
          <td><strong>${m.dimension}</strong></td>
          <td class="mono">${m.as_is.toFixed(1)}</td>
          <td class="mono">${m.to_be.toFixed(1)}</td>
          <td class="mono">+${gap}</td>
          <td><span class="tag ${prio >= 7 ? 'tag-magenta' : 'tag-blue'} mono">${prio}</span></td>
        </tr>`;
      }).join('')}</tbody>
    `;

    // Capabilities
    document.getElementById('capabilities-table').innerHTML = `
      <thead><tr><th>Code</th><th>Capacité métier</th><th>Propriétaire</th><th>Imp.</th><th>Mat.</th><th>Écart</th><th>Priorité</th></tr></thead>
      <tbody>${D.capabilities.map((c) => {
        const gap = c.importance - c.maturity;
        const prio = gap >= 3 ? 'Critique' : gap === 2 ? 'Haute' : 'Modérée';
        return `<tr>
          <td class="mono"><strong>${c.code}</strong></td>
          <td>${c.name}</td>
          <td>${c.owner}</td>
          <td class="mono">${c.importance}</td>
          <td class="mono">${c.maturity}</td>
          <td class="mono"><strong>+${gap}</strong></td>
          <td><span class="tag ${tagClass(prio)}">${prio}</span></td>
        </tr>`;
      }).join('')}</tbody>
    `;
  }

  // --- TAB 2: TIME & 6R ---
  function showAppInspector(app) {
    document.getElementById('app-inspector-body').innerHTML = `
      <div style="margin-bottom:12px">
        <span class="mono" style="font-weight:600;color:var(--cobalt)">${app.code}</span>
        <span class="tag ${tagClass(app.time)}" style="margin-left:6px">${app.time}</span>
        <span class="tag ${tagClass(app.strategy_6r)}" style="margin-left:4px">${app.strategy_6r}</span>
        <h3 style="margin:6px 0 2px;font-family:var(--font-display);font-size:17px">${app.name}</h3>
        <div class="mono muted-text">${app.hopex_name}</div>
      </div>
      <dl>
        <dt>Famille</dt><dd>${app.family}</dd>
        <dt>Fonction</dt><dd>${app.function}</dd>
        <dt>Hébergement</dt><dd>${app.hosting}</dd>
        <dt>Coût Run</dt><dd class="mono">${fmt(app.cost_kmad)} kMAD/an</dd>
        <dt>Scores (1–5)</dt><dd class="mono">Val ${app.val_metier} | Qual ${app.qual_tech} | Risq ${app.risque}</dd>
        <dt>Zone POS cible</dt><dd>${app.pos_zone_tobe} (${app.pos_quartier_tobe})</dd>
        <dt>Statut preuve</dt><dd>${app.status_evidence}</dd>
        <dt>Décision 6R</dt><dd>${app.strategy_detail}</dd>
      </dl>
    `;
  }

  function renderTimeChart() {
    const W = 640, H = 370, pad = { t: 28, r: 24, b: 44, l: 54 };
    const iw = W - pad.l - pad.r, ih = H - pad.t - pad.b;
    const xPos = (q) => pad.l + ((q - 0.5) / 4.8) * iw;
    const yPos = (v) => pad.t + ih - ((v - 1.2) / 4.2) * ih;
    const xMid = xPos(2.5), yMid = yPos(3.5);
    const colors = { Investir: '#2E6B6B', Migrer: '#EA7D24', Tolérer: '#1E6FB8', Éliminer: '#D81B60' };

    // Deterministic micro-offset for overlapping coordinates
    const seen = {};
    const points = D.applications.map((a) => {
      const k = `${a.qual_tech}-${a.val_metier}`;
      seen[k] = (seen[k] || 0) + 1;
      const idx = seen[k] - 1;
      const ox = (idx % 2 === 0 ? 1 : -1) * Math.floor((idx + 1) / 2) * 14;
      const oy = (idx % 3 - 1) * 10;
      return { app: a, cx: xPos(a.qual_tech) + ox, cy: yPos(a.val_metier) + oy };
    });

    const svg = `
      <svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg">
        <rect x="${pad.l}" y="${pad.t}" width="${xMid - pad.l}" height="${yMid - pad.t}" fill="#FEF2E8" />
        <rect x="${xMid}" y="${pad.t}" width="${pad.l + iw - xMid}" height="${yMid - pad.t}" fill="#EAF4F4" />
        <rect x="${pad.l}" y="${yMid}" width="${xMid - pad.l}" height="${pad.t + ih - yMid}" fill="#FCE8F0" />
        <rect x="${xMid}" y="${yMid}" width="${pad.l + iw - xMid}" height="${pad.t + ih - yMid}" fill="#EAF2FA" />
        <line x1="${xMid}" y1="${pad.t}" x2="${xMid}" y2="${pad.t + ih}" stroke="#1E6FB8" stroke-dasharray="5 4" stroke-width="1.4" />
        <line x1="${pad.l}" y1="${yMid}" x2="${pad.l + iw}" y2="${yMid}" stroke="#1E6FB8" stroke-dasharray="5 4" stroke-width="1.4" />
        <rect x="${pad.l}" y="${pad.t}" width="${iw}" height="${ih}" fill="none" stroke="#B4C3D3" />
        <text x="${pad.l + 10}" y="${pad.t + 18}" font-size="11" font-weight="700" fill="#B8590C">MIGRER (6 apps — 740 kMAD)</text>
        <text x="${xMid + 10}" y="${pad.t + 18}" font-size="11" font-weight="700" fill="#2E6B6B">INVESTIR (4 apps — 515 kMAD)</text>
        <text x="${pad.l + 10}" y="${pad.t + ih - 10}" font-size="11" font-weight="700" fill="#D81B60">ÉLIMINER (3 apps — 205 kMAD)</text>
        <text x="${xMid + 10}" y="${pad.t + ih - 10}" font-size="11" font-weight="700" fill="#1E6FB8">TOLÉRER (1 app — 0 kMAD)</text>
        <text x="${pad.l + iw / 2}" y="${H - 10}" text-anchor="middle" font-size="12" font-weight="600" fill="#13202E">Qualité technique (1 à 5)</text>
        <text x="16" y="${pad.t + ih / 2}" text-anchor="middle" font-size="12" font-weight="600" fill="#13202E" transform="rotate(-90 16 ${pad.t + ih / 2})">Valeur métier (1 à 5)</text>
        ${points.map((p) => {
          const r = Math.max(6, Math.min(13, 5 + p.app.cost_kmad / 45));
          return `
            <g class="time-dot" data-code="${p.app.code}" style="cursor:pointer">
              <circle cx="${p.cx}" cy="${p.cy}" r="${r}" fill="${colors[p.app.time]}" fill-opacity="0.88" stroke="#FFFFFF" stroke-width="1.5" />
              <text x="${p.cx + r + 4}" y="${p.cy + 4}" font-size="10.5" font-family="IBM Plex Mono, monospace" font-weight="600" fill="#13202E">${p.app.code}</text>
            </g>
          `;
        }).join('')}
      </svg>
    `;
    const wrap = document.getElementById('time-chart-wrap');
    wrap.innerHTML = svg;
    wrap.querySelectorAll('.time-dot').forEach((g) => {
      g.addEventListener('click', () => {
        const app = D.applications.find((a) => a.code === g.dataset.code);
        if (app) showAppInspector(app);
      });
    });
    showAppInspector(D.applications[5]); // APP-06 by default
  }

  function renderAppsTable(filter = 'ALL') {
    const rows = filter === 'ALL' ? D.applications : D.applications.filter((a) => a.time === filter);
    document.getElementById('apps-table').innerHTML = `
      <thead><tr><th>Code</th><th>Application</th><th>Famille</th><th>Coût (kMAD)</th><th>Val / Qual</th><th>TIME</th><th>Stratégie 6R</th><th>Zone POS</th></tr></thead>
      <tbody>${rows.map((a) => `
        <tr class="clickable" data-code="${a.code}">
          <td class="mono"><strong>${a.code}</strong></td>
          <td><strong>${a.name}</strong><div class="mono muted-text">${a.hopex_name}</div></td>
          <td>${a.family}</td>
          <td class="mono">${fmt(a.cost_kmad)}</td>
          <td class="mono">${a.val_metier} / ${a.qual_tech}</td>
          <td><span class="tag ${tagClass(a.time)}">${a.time}</span></td>
          <td><span class="tag ${tagClass(a.strategy_6r)}">${a.strategy_6r}</span></td>
          <td>${a.pos_zone_tobe}</td>
        </tr>
      `).join('')}</tbody>
    `;
    document.querySelectorAll('#apps-table tbody tr').forEach((tr) => {
      tr.addEventListener('click', () => {
        const app = D.applications.find((a) => a.code === tr.dataset.code);
        if (app) showAppInspector(app);
      });
    });
  }

  document.querySelectorAll('#time-filters .filter-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('#time-filters .filter-btn').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      renderAppsTable(btn.dataset.filter);
    });
  });

  // --- TAB 3: POS & FLUX ---
  function renderTopology(mode) {
    const stage = document.getElementById('topo-stage');
    if (mode === 'asis') {
      stage.innerHTML = `
        <svg viewBox="0 0 920 310" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <marker id="arrRed" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><path d="M0,0 L8,3 L0,6 Z" fill="#D81B60"/></marker>
            <marker id="arrOrg" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><path d="M0,0 L8,3 L0,6 Z" fill="#EA7D24"/></marker>
            <marker id="arrTeal" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><path d="M0,0 L8,3 L0,6 Z" fill="#2E6B6B"/></marker>
          </defs>
          <!-- Nodes -->
          <g font-family="IBM Plex Sans, sans-serif" font-size="11.5" font-weight="600" text-anchor="middle">
            <rect x="40" y="22" width="130" height="44" rx="3" fill="#EAF2FA" stroke="#1E6FB8" /><text x="105" y="48" fill="#13202E">APP-01 ROKHAS</text>
            <rect x="395" y="22" width="130" height="44" rx="3" fill="#EAF2FA" stroke="#1E6FB8" /><text x="460" y="48" fill="#13202E">APP-07 TAAMIR</text>
            <rect x="740" y="22" width="130" height="44" rx="3" fill="#EAF2FA" stroke="#1E6FB8" /><text x="805" y="48" fill="#13202E">APP-08 CHIKAYA</text>

            <rect x="40" y="128" width="130" height="44" rx="3" fill="#FFFFFF" stroke="#1E6FB8" /><text x="105" y="154" fill="#13202E">APP-03 AutoCAD</text>
            <rect x="240" y="128" width="140" height="44" rx="3" fill="#FFFFFF" stroke="#1E6FB8" /><text x="310" y="154" fill="#13202E">APP-02 ArcGIS/BDU</text>
            <rect x="490" y="128" width="140" height="44" rx="3" fill="#FFFFFF" stroke="#1E6FB8" /><text x="560" y="154" fill="#13202E">APP-04 auah.ma</text>
            <rect x="740" y="128" width="130" height="44" rx="3" fill="#FCE8F0" stroke="#D81B60" /><text x="805" y="154" fill="#D81B60">APP-14 Shadow IT</text>

            <rect x="240" y="232" width="140" height="44" rx="3" fill="#FCE8F0" stroke="#D81B60" /><text x="310" y="258" fill="#D81B60">APP-06 SI Interne</text>
            <rect x="490" y="232" width="140" height="44" rx="3" fill="#FFFFFF" stroke="#1E6FB8" /><text x="560" y="258" fill="#13202E">APP-05 E-Note</text>
            <rect x="40" y="232" width="130" height="44" rx="3" fill="#FFFFFF" stroke="#1E6FB8" /><text x="105" y="258" fill="#13202E">APP-11 Finance</text>
            <rect x="740" y="232" width="130" height="44" rx="3" fill="#FCE8F0" stroke="#D81B60" /><text x="805" y="258" fill="#D81B60">APP-10 Archives</text>
          </g>
          <!-- Spaghetti flows -->
          <path d="M135,66 L265,232" stroke="#D81B60" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#arrRed)" />
          <path d="M160,66 L270,128" stroke="#D81B60" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#arrRed)" />
          <line x1="170" y1="150" x2="240" y2="150" stroke="#EA7D24" stroke-width="1.8" marker-end="url(#arrOrg)" />
          <path d="M380,165 L490,240" stroke="#EA7D24" stroke-width="1.8" marker-end="url(#arrOrg)" />
          <line x1="560" y1="172" x2="560" y2="232" stroke="#2E6B6B" stroke-width="2" marker-end="url(#arrTeal)" />
          <path d="M490,165 L380,240" stroke="#EA7D24" stroke-width="1.8" marker-end="url(#arrOrg)" />
          <path d="M350,128 L430,66" stroke="#EA7D24" stroke-width="1.8" marker-end="url(#arrOrg)" />
          <line x1="805" y1="66" x2="805" y2="128" stroke="#D81B60" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#arrRed)" />
          <line x1="240" y1="254" x2="170" y2="254" stroke="#D81B60" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#arrRed)" />
          <path d="M380,254 L740,165" stroke="#D81B60" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#arrRed)" />
          <text x="460" y="300" text-anchor="middle" font-size="11.5" fill="#4C6074">Pointillé magenta : ressaisie manuelle (6/12) | Orange : fichier plat / semi-auto (5/12) | Sarcelle : automatique (1/12)</text>
        </svg>
      `;
    } else {
      stage.innerHTML = `
        <svg viewBox="0 0 920 290" xmlns="http://www.w3.org/2000/svg">
          <g font-family="IBM Plex Sans, sans-serif" font-size="11.5" font-weight="600" text-anchor="middle">
            <rect x="40" y="24" width="175" height="46" rx="3" fill="#EAF2FA" stroke="#1E6FB8" /><text x="127" y="51" fill="#13202E">ROKHAS / TAAMIR / Chikaya</text>
            <rect x="260" y="24" width="185" height="46" rx="3" fill="#EAF2FA" stroke="#1E6FB8" /><text x="352" y="51" fill="#13202E">Portail auah.ma &amp; E-Note</text>
            <rect x="490" y="24" width="185" height="46" rx="3" fill="#EAF2FA" stroke="#1E6FB8" /><text x="582" y="51" fill="#13202E">Partenaires ANCFCC / BET</text>
            <rect x="715" y="24" width="165" height="46" rx="3" fill="#FEF2E8" stroke="#EA7D24" /><text x="797" y="51" fill="#B8590C">IAM / SSO Keycloak + MFA</text>

            <rect x="40" y="114" width="840" height="48" rx="3" fill="#2E6B6B" />
            <text x="460" y="143" fill="#FFFFFF" font-size="13">GESTIONNAIRE DE FLUX — API GATEWAY / BUS ESB (REST JSON, OGC WFS/GeoJSON, OAuth2)</text>

            <rect x="40" y="206" width="190" height="48" rx="3" fill="#EAF4F4" stroke="#2E6B6B" /><text x="135" y="234" fill="#13202E">Référentiel Foncier BDU Vecteur</text>
            <rect x="255" y="206" width="190" height="48" rx="3" fill="#EAF4F4" stroke="#2E6B6B" /><text x="350" y="234" fill="#13202E">SI Métier Mutualisé &amp; CAUA</text>
            <rect x="470" y="206" width="190" height="48" rx="3" fill="#EAF4F4" stroke="#2E6B6B" /><text x="565" y="234" fill="#13202E">GED / SAE 10 ans &amp; Loi 43-20</text>
            <rect x="685" y="206" width="195" height="48" rx="3" fill="#EAF4F4" stroke="#2E6B6B" /><text x="782" y="234" fill="#13202E">ERP Support &amp; DWH Veille BI</text>
          </g>
          ${[127, 352, 582, 797].map((x) => `<line x1="${x}" y1="70" x2="${x}" y2="114" stroke="#1E6FB8" stroke-width="2" />`).join('')}
          ${[135, 350, 565, 782].map((x) => `<line x1="${x}" y1="162" x2="${x}" y2="206" stroke="#2E6B6B" stroke-width="2" />`).join('')}
          <text x="460" y="280" text-anchor="middle" font-size="11.5" fill="#2E6B6B">100% des flux critiques supervisés via contrats OpenAPI 3 et normes OGC — zéro ressaisie manuelle</text>
        </svg>
      `;
    }
  }

  document.querySelectorAll('#topo-toggle .seg-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('#topo-toggle .seg-btn').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      renderTopology(btn.dataset.mode);
    });
  });

  const POS_ZONES = [
    { id: 'Échange', title: 'Zone Échange (Prises externes)', span: 'span-3', desc: 'Portail e-services mutualisé (auah.ma, NR, paiement CMI), plateformes nationales (ROKHAS, TAAMIR Vecteur, Chikaya) et portail partenaires BET/ANCFCC.' },
    { id: 'Opération', title: 'Zone Opération (Cœur métier)', span: '', desc: 'Planification urbaine (SDAU, PA, CAUA sismique), instruction des autorisations, E-Note < 24h et suivi des grands projets / infractions Loi 66-12.' },
    { id: 'Référentiel', title: 'Zone Référentiel (Golden sources)', span: '', desc: 'Référentiel foncier et parcellaire unique (BDU Vecteur Lambert Maroc synchronisée ANCFCC), annuaire IAM/SSO Keycloak et référentiel normatif.' },
    { id: 'Ressources', title: 'Zone Ressources (Support mutualisé)', span: '', desc: 'GED/SAE 10 ans et E-Parapheur Loi 43-20, ERP Budget/Compta/Marchés, SIRH et formation, messagerie souveraine collaborative.' },
    { id: 'Décisionnelle', title: 'Zone Décisionnelle (Veille urbaine)', span: '', desc: 'Entrepôt de données historisé (DWH), historique parcellaire complet et veille urbaine par imagerie satellitaire 10 m (planifié vs réalisé).' },
    { id: 'Pilotage', title: 'Zone Pilotage (Gouvernance)', span: '', desc: 'Tableaux de bord COSI et tutelle MATNUHPV, SMQ ISO 9000, registre des traitements CNDP (Loi 09-08) et référentiel MEGA HOPEX.' }
  ];

  function renderPos() {
    const bp = document.getElementById('pos-blueprint');
    bp.innerHTML = `
      <div class="pos-zone span-3 active" data-zone="Échange">
        <div class="pos-zone-title">${POS_ZONES[0].title}</div>
        <div class="pos-zone-items">${POS_ZONES[0].desc}</div>
      </div>
      <div class="pos-zone bus-bar">Gestionnaire de flux — API Gateway / Bus ESB et IAM / SSO (Couplage faible : n liaisons)</div>
      ${POS_ZONES.slice(1).map((z) => `
        <div class="pos-zone" data-zone="${z.id}">
          <div class="pos-zone-title">${z.title}</div>
          <div class="pos-zone-items">${z.desc}</div>
        </div>
      `).join('')}
    `;
    const updateDetail = (zoneId) => {
      const z = POS_ZONES.find((x) => x.id === zoneId);
      const apps = D.applications.filter((a) => a.pos_zone_tobe.toLowerCase().includes(zoneId.toLowerCase()));
      document.getElementById('pos-detail').innerHTML = `
        <strong>${z.title}</strong> — ${z.desc}
        <div style="margin-top:8px">Applications rattachées (${apps.length}) : ${apps.length ? apps.map((a) => `<span class="tag tag-blue mono" style="margin-right:4px">${a.code} ${a.name}</span>`).join('') : '<span class="muted-text">Brique structurante cible (création To-Be)</span>'}</div>
      `;
    };
    bp.querySelectorAll('.pos-zone[data-zone]').forEach((el) => {
      el.addEventListener('click', () => {
        bp.querySelectorAll('.pos-zone').forEach((x) => x.classList.remove('active'));
        el.classList.add('active');
        updateDetail(el.dataset.zone);
      });
    });
    updateDetail('Échange');

    document.getElementById('flows-table').innerHTML = `
      <thead><tr><th>Flux</th><th>Source</th><th>Cible</th><th>Objet échangé</th><th>Mode As-Is</th><th>Preuve</th><th>Anomalie constatée</th></tr></thead>
      <tbody>${D.flows_as_is.map((f) => `
        <tr>
          <td class="mono"><strong>${f.code}</strong></td>
          <td class="mono">${f.source}</td>
          <td class="mono">${f.target}</td>
          <td>${f.object}</td>
          <td><span class="tag ${tagClass(f.mode)}">${f.mode}</span></td>
          <td><span class="tag ${tagClass(f.evidence_class)}">${f.evidence_class}</span></td>
          <td>${f.violation}</td>
        </tr>
      `).join('')}</tbody>
    `;
  }

  // --- TAB 4: SCENARIOS & TCO ---
  function renderScenarios(costWeightPct) {
    document.getElementById('cost-weight-val').textContent = costWeightPct + '%';
    const wCost = costWeightPct / 100;
    const rem = 1 - wCost;
    // Redistribute remaining weight proportionally to base non-cost weights (0.25, 0.25, 0.15, 0.15 = 0.80)
    const wAlign = rem * (0.25 / 0.80);
    const wVal = rem * (0.25 / 0.80);
    const wRisk = rem * (0.15 / 0.80);
    const wFeas = rem * (0.15 / 0.80);

    const scored = D.scenarios.map((s) => {
      const score = s.scores.align * wAlign + s.scores.value * wVal + s.scores.cost * wCost + s.scores.risk * wRisk + s.scores.feasibility * wFeas;
      return { ...s, weighted: score };
    });
    const maxScore = Math.max(...scored.map((s) => s.weighted));

    document.getElementById('scenario-cards').innerHTML = scored.map((s) => `
      <div class="scenario-row ${s.weighted === maxScore ? 'winner' : ''}">
        <div>
          <strong>${s.code} — ${s.name}</strong>
          ${s.weighted === maxScore ? '<span class="tag tag-teal" style="margin-left:6px">Recommandé</span>' : ''}
          <div class="muted-text" style="margin-top:3px">CAPEX : ${fmt(s.capex_kmad)} kMAD | OPEX 4 ans : ${fmt(s.opex_4y_kmad)} kMAD</div>
        </div>
        <div class="scenario-score">${s.weighted.toFixed(2)}<span style="font-size:13px;color:var(--ink-muted)"> / 5</span></div>
      </div>
    `).join('');
  }

  function renderTcoChart() {
    const yrs = D.waves.map((w) => w.year);
    const inac = D.waves.map((w) => w.inaction_opex_kmad);
    const opex = D.waves.map((w) => w.opex_target_kmad);
    const tot = D.waves.map((w) => w.capex_kmad + w.opex_target_kmad);

    const W = 560, H = 260, pad = { t: 24, r: 24, b: 36, l: 54 };
    const iw = W - pad.l - pad.r, ih = H - pad.t - pad.b;
    const xP = (i) => pad.l + (i / (yrs.length - 1)) * iw;
    const yP = (v) => pad.t + ih - (v / 3000) * ih;
    const pathOf = (arr) => arr.map((v, i) => `${i === 0 ? 'M' : 'L'}${xP(i)},${yP(v)}`).join(' ');

    document.getElementById('tco-chart').innerHTML = `
      <svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg">
        ${[0, 1000, 2000, 3000].map((v) => `
          <line x1="${pad.l}" y1="${yP(v)}" x2="${pad.l + iw}" y2="${yP(v)}" stroke="#E2E8F0" stroke-dasharray="4 3" />
          <text x="${pad.l - 8}" y="${yP(v) + 4}" text-anchor="end" font-size="10.5" font-family="IBM Plex Mono, monospace" fill="#4C6074">${v}</text>
        `).join('')}
        <path d="${pathOf(inac)}" fill="none" stroke="#D81B60" stroke-width="2.4" stroke-dasharray="6 4" />
        <path d="${pathOf(tot)}" fill="none" stroke="#1E6FB8" stroke-width="2.4" />
        <path d="${pathOf(opex)}" fill="none" stroke="#2E6B6B" stroke-width="2.4" />
        ${yrs.map((y, i) => `
          <circle cx="${xP(i)}" cy="${yP(inac[i])}" r="4" fill="#D81B60" />
          <circle cx="${xP(i)}" cy="${yP(tot[i])}" r="4" fill="#1E6FB8" />
          <circle cx="${xP(i)}" cy="${yP(opex[i])}" r="4" fill="#2E6B6B" />
          <text x="${xP(i)}" y="${H - 12}" text-anchor="middle" font-size="11.5" font-weight="600" fill="#13202E">${y}</text>
        `).join('')}
        <text x="${pad.l}" y="14" font-size="11" fill="#D81B60">--- Inaction (+5%/an)</text>
        <text x="${pad.l + 150}" y="14" font-size="11" fill="#1E6FB8">― Total S2 (CAPEX+OPEX)</text>
        <text x="${pad.l + 335}" y="14" font-size="11" fill="#2E6B6B">― OPEX Cible S2</text>
      </svg>
    `;

    document.getElementById('tco-table').innerHTML = `
      <thead><tr><th>Année</th><th>Inaction (+5 %/an)</th><th>CAPEX S2</th><th>OPEX S2</th><th>Économie OPEX</th></tr></thead>
      <tbody>${D.waves.map((w) => `
        <tr>
          <td class="mono"><strong>${w.year} (${w.wave})</strong></td>
          <td class="mono">${w.inaction_opex_kmad.toFixed(1).replace('.', ',')}</td>
          <td class="mono">${fmt(w.capex_kmad)}</td>
          <td class="mono">${fmt(w.opex_target_kmad)}</td>
          <td class="mono" style="color:var(--teal)"><strong>+${(w.inaction_opex_kmad - w.opex_target_kmad).toFixed(1).replace('.', ',')}</strong></td>
        </tr>
      `).join('')}</tbody>
    `;

    const casesOrder = ['conservative', 'central_consolidated', 'budgetary_strict', 'optimistic'];
    document.getElementById('fin-cases-table').innerHTML = `
      <thead><tr><th>Cas financier (2027–2032, r = 6 %)</th><th>CAPEX</th><th>ROI 5 ans</th><th>VAN 5 ans</th><th>ROI 6 ans</th><th>VAN 6 ans</th><th>Payback</th></tr></thead>
      <tbody>${casesOrder.map((k) => {
        const c = D.financial_model.cases[k];
        const cls = k === 'central_consolidated' ? 'font-weight:700;background:#EAF4F4' : '';
        return `<tr style="${cls}">
          <td>${c.label}</td>
          <td class="mono">${fmt(c.capex_kmad)}</td>
          <td class="mono">${c.roi_5y_pct >= 0 ? '+' : ''}${c.roi_5y_pct.toFixed(1).replace('.', ',')} %</td>
          <td class="mono">${c.npv_5y_kmad >= 0 ? '+' : ''}${c.npv_5y_kmad.toFixed(1).replace('.', ',')}</td>
          <td class="mono">${c.roi_6y_pct >= 0 ? '+' : ''}${c.roi_6y_pct.toFixed(1).replace('.', ',')} %</td>
          <td class="mono">${c.npv_6y_kmad >= 0 ? '+' : ''}${c.npv_6y_kmad.toFixed(1).replace('.', ',')}</td>
          <td class="mono"><strong>${c.payback_years.toFixed(2).replace('.', ',')} ans</strong></td>
        </tr>`;
      }).join('')}</tbody>
    `;
  }

  document.getElementById('cost-weight-slider').addEventListener('input', (e) => {
    renderScenarios(Number(e.target.value));
  });

  // --- TAB 5: ROADMAP & RACI ---
  const WAVE_SPAN = {
    L01: [0, 12], L02: [5, 14], L03: [10, 14],
    L04: [20, 16], L05: [27, 17], L06: [32, 16], L07: [35, 15],
    L08: [50, 16], L09: [53, 18], L10: [58, 16],
    L11: [75, 15], L12: [82, 17]
  };
  const WAVE_COLOR = { V1: '#2E6B6B', V2: '#1E6FB8', V3: '#EA7D24', V4: '#D81B60' };

  function renderRoadmap(wave = 'ALL') {
    const lots = wave === 'ALL' ? D.lots : D.lots.filter((l) => l.wave === wave);
    document.getElementById('gantt-stage').innerHTML = `
      <div class="gantt-header">
        <div>Lot et périmètre</div>
        <div class="gantt-years"><span>2027 (V1)</span><span>2028 (V2)</span><span>2029 (V3)</span><span>2030 (V4)</span></div>
        <div style="text-align:right">CAPEX</div>
      </div>
      ${lots.map((l) => {
        const [left, width] = WAVE_SPAN[l.code] || [0, 20];
        return `
          <div class="gantt-row">
            <div class="gantt-title"><span class="mono" style="color:var(--cobalt)">${l.code}</span> ${l.name}</div>
            <div class="gantt-grid"><div class="gantt-bar" style="left:${left}%;width:${width}%;background:${WAVE_COLOR[l.wave]}"></div></div>
            <div class="mono" style="text-align:right"><strong>${fmt(l.cost_kmad)}</strong></div>
          </div>
        `;
      }).join('')}
    `;
  }

  document.querySelectorAll('#wave-filters .filter-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('#wave-filters .filter-btn').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      renderRoadmap(btn.dataset.wave);
    });
  });

  function renderGovernance() {
    document.getElementById('raci-table').innerHTML = `
      <thead><tr><th>Décision de gouvernance</th><th>Sponsor</th><th>Com. Archi</th><th>Sce IT</th><th>RSSI/DPO</th><th>Métiers</th></tr></thead>
      <tbody>${D.raci.map((r) => `
        <tr>
          <td>${r.decision}</td>
          <td class="mono"><strong>${r.sponsor}</strong></td>
          <td class="mono"><strong>${r.archi}</strong></td>
          <td class="mono">${r.it}</td>
          <td class="mono">${r.rssi}</td>
          <td class="mono">${r.metier}</td>
        </tr>
      `).join('')}</tbody>
    `;

    document.getElementById('kpi-table').innerHTML = `
      <thead><tr><th>Code</th><th>Indicateur</th><th>As-Is</th><th>Cible 2030</th></tr></thead>
      <tbody>${D.kpis.map((k) => `
        <tr>
          <td class="mono"><strong>${k.code}</strong></td>
          <td>${k.name}</td>
          <td class="mono">${k.as_is}</td>
          <td class="mono" style="color:var(--teal)"><strong>${k.target}</strong></td>
        </tr>
      `).join('')}</tbody>
    `;
  }

  // --- TAB 6: TRACABILITE & HYPOTHESES ---
  function renderTraceability(objFilter = 'ALL') {
    const rows = objFilter === 'ALL' ? D.traceability : D.traceability.filter((t) => t.objective_id === objFilter);
    document.getElementById('trace-table').innerHTML = `
      <thead><tr><th>ID</th><th>Source &amp; Preuve</th><th>Constat As-Is</th><th>Obj.</th><th>Composants To-Be</th><th>Lot &amp; CAPEX</th><th>KPIs</th><th>Critère d'acceptation</th></tr></thead>
      <tbody>${rows.map((t) => `
        <tr>
          <td class="mono"><strong>${t.id}</strong></td>
          <td><div class="mono" style="font-size:11px">${t.source_id}</div><span class="tag ${tagClass(t.evidence_class)}">${t.evidence_class}</span></td>
          <td>${t.constat_asis}</td>
          <td class="mono"><strong>${t.objective_id}</strong></td>
          <td>${t.tobe_components.join(', ')}</td>
          <td class="mono"><strong>${t.lot_id}</strong> (${fmt(t.budget_kmad)} kMAD)</td>
          <td class="mono">${t.kpis.join(', ')}</td>
          <td>${t.acceptance_criteria}</td>
        </tr>
      `).join('')}</tbody>
    `;

    document.getElementById('hypotheses-table').innerHTML = `
      <thead><tr><th>ID</th><th>Classe</th><th>Énoncé de l'hypothèse</th><th>Justification factuelle</th><th>Validation requise</th></tr></thead>
      <tbody>${D.hypotheses.map((h) => `
        <tr>
          <td class="mono"><strong>${h.id}</strong></td>
          <td><span class="tag ${tagClass(h.evidence_class)}">${h.evidence_class}</span></td>
          <td>${h.statement}</td>
          <td>${h.justification}</td>
          <td>${h.validation}</td>
        </tr>
      `).join('')}</tbody>
    `;
  }

  document.querySelectorAll('#trace-filters .filter-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('#trace-filters .filter-btn').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      renderTraceability(btn.dataset.obj);
    });
  });

  // --- TAB 7: BPMN & ARCHIMATE ---
  function renderFallbackBpmnSvg(key) {
    const canvas = document.getElementById('bpmn-canvas');
    if (key === 'p01') {
      canvas.innerHTML = `
        <svg viewBox="0 0 1060 390" style="width:100%;height:auto;padding:14px" xmlns="http://www.w3.org/2000/svg">
          <!-- External Pool ROKHAS -->
          <rect x="10" y="10" width="1040" height="58" fill="#EAF2FA" stroke="#1E6FB8" stroke-width="1.6" />
          <text x="530" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#1E6FB8">POOL EXTERNE : Demandeur / Architecte &amp; Plateforme Nationale ROKHAS (DGCT)</text>
          <!-- Internal Pool AUAH -->
          <rect x="10" y="110" width="1040" height="120" fill="#FCE8F0" fill-opacity="0.40" stroke="#B4C3D3" />
          <rect x="10" y="230" width="1040" height="145" fill="#EAF2FA" fill-opacity="0.45" stroke="#B4C3D3" />
          <text x="24" y="175" font-size="11" font-weight="700" fill="#D81B60">B. Suivi</text>
          <text x="24" y="305" font-size="11" font-weight="700" fill="#2E6B6B">Instruction</text>
          <circle cx="130" cy="170" r="16" fill="#EAF4F4" stroke="#2E6B6B" stroke-width="2.5" />
          <rect x="210" y="140" width="155" height="60" rx="6" fill="#FFFFFF" stroke="#D81B60" stroke-width="1.8" />
          <text x="287" y="167" text-anchor="middle" font-size="11.5" font-weight="600">Imprimer &amp; parapher</text>
          <text x="287" y="183" text-anchor="middle" font-size="10.5" fill="#D81B60">(Rupture papier)</text>
          <rect x="415" y="140" width="160" height="60" rx="6" fill="#FFFFFF" stroke="#D81B60" stroke-width="1.8" />
          <text x="495" y="167" text-anchor="middle" font-size="11.5" font-weight="600">Ressaisie manuelle</text>
          <text x="495" y="183" text-anchor="middle" font-size="10.5" fill="#D81B60">dans SI interne (APP-06)</text>
          <rect x="415" y="272" width="160" height="60" rx="6" fill="#FFFFFF" stroke="#1E6FB8" stroke-width="1.8" />
          <text x="495" y="306" text-anchor="middle" font-size="11.5" font-weight="600">Vérif. PA/CAUA ArcGIS</text>
          <polygon points="650,277 675,302 650,327 625,302" fill="#FEF2E8" stroke="#EA7D24" stroke-width="2" />
          <text x="650" y="307" text-anchor="middle" font-size="13" font-weight="700">X</text>
          <rect x="730" y="242" width="165" height="48" rx="6" fill="#FFFFFF" stroke="#2E6B6B" stroke-width="1.6" />
          <text x="812" y="270" text-anchor="middle" font-size="11" font-weight="600">Avis Favorable + Fact.</text>
          <rect x="730" y="310" width="165" height="48" rx="6" fill="#FFFFFF" stroke="#D81B60" stroke-width="1.6" />
          <text x="812" y="338" text-anchor="middle" font-size="11" font-weight="600">Défavorable (-203 kMAD)</text>
          <circle cx="975" cy="302" r="16" fill="#FCE8F0" stroke="#D81B60" stroke-width="3.5" />
          <!-- Message Flows (dashed) -->
          <line x1="130" y1="68" x2="130" y2="154" stroke="#1E6FB8" stroke-width="1.8" stroke-dasharray="5 4" />
          <text x="142" y="96" font-size="10.5" fill="#1E6FB8">MessageFlow : Dépôt rokhas.ma</text>
          <line x1="975" y1="286" x2="975" y2="68" stroke="#1E6FB8" stroke-width="1.8" stroke-dasharray="5 4" />
          <text x="775" y="96" font-size="10.5" fill="#1E6FB8">MessageFlow : Notif. (Arch. 6 mois)</text>
          <path d="M146,170 H210 M365,170 H415 M495,200 V272 M575,302 H625 M650,277 V266 H730 M650,327 V334 H730 M895,266 H932 V302 H959 M895,334 H932 V302" fill="none" stroke="#13202E" stroke-width="1.8" />
        </svg>
      `;
    } else {
      canvas.innerHTML = `
        <svg viewBox="0 0 1020 365" style="width:100%;height:auto;padding:14px" xmlns="http://www.w3.org/2000/svg">
          <rect x="10" y="10" width="1000" height="58" fill="#EAF2FA" stroke="#1E6FB8" stroke-width="1.6" />
          <text x="510" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#1E6FB8">POOL EXTERNE : Usager / Architecte / Notaire (Portail E-Services auah.ma)</text>
          <rect x="10" y="110" width="1000" height="125" fill="#EAF4F4" fill-opacity="0.55" stroke="#B4C3D3" />
          <rect x="10" y="235" width="1000" height="115" fill="#EAF2FA" fill-opacity="0.55" stroke="#B4C3D3" />
          <text x="24" y="176" font-size="11" font-weight="700" fill="#2E6B6B">API / BDU</text>
          <text x="24" y="298" font-size="11" font-weight="700" fill="#EA7D24">Topographie</text>
          <circle cx="130" cy="172" r="16" fill="#EAF4F4" stroke="#2E6B6B" stroke-width="2.5" />
          <rect x="200" y="142" width="165" height="60" rx="6" fill="#FFFFFF" stroke="#2E6B6B" stroke-width="1.8" />
          <text x="282" y="176" text-anchor="middle" font-size="11.5" font-weight="600">SSO &amp; Paiement CMI</text>
          <rect x="415" y="142" width="175" height="60" rx="6" fill="#FFFFFF" stroke="#2E6B6B" stroke-width="1.8" />
          <text x="502" y="176" text-anchor="middle" font-size="11.5" font-weight="600">Intersection BDU + ANCFCC</text>
          <rect x="415" y="262" width="175" height="60" rx="6" fill="#FFFFFF" stroke="#EA7D24" stroke-width="1.8" />
          <text x="502" y="296" text-anchor="middle" font-size="11.5" font-weight="600">Contrôle &amp; Signature 43-20</text>
          <rect x="655" y="142" width="175" height="60" rx="6" fill="#FFFFFF" stroke="#2E6B6B" stroke-width="1.8" />
          <text x="742" y="176" text-anchor="middle" font-size="11.5" font-weight="600">PDF QR-Code + GED 10 ans</text>
          <circle cx="915" cy="172" r="16" fill="#EAF2FA" stroke="#1E6FB8" stroke-width="3.5" />
          <line x1="130" y1="68" x2="130" y2="156" stroke="#1E6FB8" stroke-width="1.8" stroke-dasharray="5 4" />
          <text x="142" y="96" font-size="10.5" fill="#1E6FB8">MessageFlow : Demande NR WebSIG</text>
          <line x1="915" y1="156" x2="915" y2="68" stroke="#1E6FB8" stroke-width="1.8" stroke-dasharray="5 4" />
          <text x="710" y="96" font-size="10.5" fill="#1E6FB8">MessageFlow : NR signée (&lt; 24h)</text>
          <path d="M146,172 H200 M365,172 H415 M502,202 V262 M590,292 H742 V202 M830,172 H899" fill="none" stroke="#13202E" stroke-width="1.8" />
        </svg>
      `;
    }
  }

  async function renderBpmn(key) {
    currentBpmnKey = key;
    const status = document.getElementById('bpmn-status');
    const dl = document.getElementById('bpmn-download');
    dl.href = key === 'p01'
      ? '../hopex/bpmn/P01_Instruction_Autorisations_AsIs.bpmn'
      : '../hopex/bpmn/P02_Note_Renseignement_ToBe.bpmn';

    const xml = key === 'p01' ? M.bpmn_p01 : M.bpmn_p02;
    const container = document.getElementById('bpmn-canvas');

    if (window.BpmnJS) {
      try {
        if (!bpmnViewer) {
          container.innerHTML = '';
          bpmnViewer = new window.BpmnJS({ container: '#bpmn-canvas' });
        }
        await bpmnViewer.importXML(xml);
        bpmnViewer.get('canvas').zoom('fit-viewport');
        status.textContent = 'Moteur bpmn-js actif (XML BPMN 2.0 + DI)';
        return;
      } catch (err) {
        console.warn('bpmn-js fallback:', err);
      }
    }
    renderFallbackBpmnSvg(key);
    status.textContent = 'Rendu vectoriel local (hors ligne)';
  }

  document.querySelectorAll('#bpmn-switcher .seg-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('#bpmn-switcher .seg-btn').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      renderBpmn(btn.dataset.bpmn);
    });
  });

  document.getElementById('bpmn-zoom-in').addEventListener('click', () => {
    if (bpmnViewer) {
      const c = bpmnViewer.get('canvas');
      c.zoom(c.zoom() * 1.2);
    }
  });
  document.getElementById('bpmn-zoom-out').addEventListener('click', () => {
    if (bpmnViewer) {
      const c = bpmnViewer.get('canvas');
      c.zoom(c.zoom() * 0.85);
    }
  });
  document.getElementById('bpmn-fit').addEventListener('click', () => {
    if (bpmnViewer) bpmnViewer.get('canvas').zoom('fit-viewport');
  });

  function renderArchiTable(layer = 'ALL') {
    const els = layer === 'ALL' ? M.archimate.elements : M.archimate.elements.filter((e) => e.type === layer);
    document.getElementById('archi-table').innerHTML = `
      <thead><tr><th>Type ArchiMate</th><th>Nom de l'élément</th><th>Documentation / Attributs</th></tr></thead>
      <tbody>${els.map((e) => `
        <tr>
          <td><span class="tag tag-blue mono">${e.type}</span></td>
          <td><strong>${e.name}</strong></td>
          <td class="muted-text">${e.doc || '—'}</td>
        </tr>
      `).join('')}</tbody>
    `;
  }

  document.querySelectorAll('#archi-filters .filter-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('#archi-filters .filter-btn').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      renderArchiTable(btn.dataset.layer);
    });
  });

  // Initial render
  renderSynthese();
  renderTimeChart();
  renderAppsTable('ALL');
  renderTopology('asis');
  renderPos();
  renderScenarios(20);
  renderTcoChart();
  renderRoadmap('ALL');
  renderGovernance();
  renderTraceability('ALL');
  renderArchiTable('ALL');
})();
