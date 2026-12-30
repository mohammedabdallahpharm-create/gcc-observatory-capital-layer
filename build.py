import json, pathlib
edges=[
 dict(f="ADQ (Abu Dhabi)",t="PureHealth",c="UAE",k="Ownership",e="VERIFIED",d="ADQ became PureHealth's largest shareholder when SEHA and Daman were consolidated into PureHealth (Jan 2022). Other named holders: Alpha Dhabi, IHC, AH Capital, Ataa.",s="PureHealth / ADQ announcement summary",u="https://www.adsmehub.ae/en/explore/post-details/adq-to-create-the-uaes-largest-healthcare-platform"),
 dict(f="PureHealth",t="Daman + SEHA",c="UAE",k="Ownership",e="VERIFIED",d="Daman (health insurer) and SEHA (public provider) sit inside one group — payer and provider under shared Abu Dhabi-linked ownership.",s="PureHealth",u="https://purehealth.ae/purehealths-cofounder-group-coo-reveals-its-plans-to-increase-lifespans/"),
 dict(f="ADQ",t="Munich Re stake in Daman",c="UAE",k="Reinsurance",e="ANNOUNCED",d="ADQ agreed to acquire Munich Re's remaining 20% of Daman (Oct 2021); Munich Re was to continue as Daman's reinsurer. Ownership exited, reinsurance link stayed.",s="Emirates News Agency (WAM)",u="https://www.wam.ae/en/article/hszrdadq-adq-acquires-remaining-shares-daman"),
 dict(f="PureHealth (UAE)",t="Circle Health Group (UK)",c="UK",k="Ownership",e="VERIFIED",d="Completed acquisition of the UK's largest private hospital group for AED 4.41bn ($1.2bn), bought from US-based Centene.",s="PureHealth",u="https://purehealth.ae/purehealth-completes-acquisition-of-uks-largest-private-healthcare-group/"),
 dict(f="PureHealth (UAE)",t="Ardent Health (USA)",c="USA",k="Ownership",e="VERIFIED",d="26.05% stake acquired May 2023 for $500m; diluted to 21.63% after Ardent's July 2024 NYSE IPO.",s="PureHealth earnings release",u="https://purehealth.ae/wp-content/uploads/2024/10/20240930-PureHealth-Earnings-Release-EN.pdf"),
 dict(f="Mubadala + G42",t="M42",c="UAE",k="Ownership",e="VERIFIED",d="M42 formed by combining G42 Healthcare with Mubadala Health; shareholders named are Mubadala Investment Company and G42.",s="M42 brochure",u="https://m42.ae/media/t1vhxuxt/m42-eng-brochure-_1q2026.pdf"),
 dict(f="Cleveland Clinic (USA model)",t="Cleveland Clinic Abu Dhabi / M42",c="USA",k="Partnership",e="VERIFIED",d="CCAD is part of M42 and an extension of the US Cleveland Clinic model of care. This is a care-model partnership — not stated as US equity ownership.",s="Abu Dhabi Media Office",u="https://www.mediaoffice.abudhabi/en/health/m42-appoints-hasan-jasem-al-nowais-as-chairman-of-board-of-directors-of-cleveland-clinic-abu-dhabi/"),
 dict(f="Bupa Investments Overseas (UK group)",t="Bupa Arabia",c="UK",k="Ownership",e="VERIFIED",d="Bupa Investments Overseas Limited controls 43.25% of Bupa Arabia; Nazer Group 7.3%; no other holder above 5.005% (company FAQ).",s="Bupa Arabia investor FAQ",u="https://www.bupa.com.sa/en/IR/FAQs"),
 dict(f="GOSI (Saudi state pension)",t="Tawuniya",c="Saudi Arabia",k="Ownership",e="VERIFIED",d="GOSI held 25.86% per Tawuniya's 2024 annual report as reported secondarily; rest largely public float. Treat % as dated, recheck before quoting.",s="WCRC summary of 2024 annual report",u="https://www.wcrcint.com/mena-most-powerful-brands-2026/tawuniya/"),
 dict(f="PIF (Saudi sovereign fund)",t="Saudi Re",c="Saudi Arabia",k="Reinsurance",e="VERIFIED",d="PIF acquired 23.08% of Saudi Re via capital increase, completed 1 Jan 2025, positioning it as national reinsurer.",s="Saudi Re",u="https://saudire.net/the-completion-of-pif-transaction/"),
 dict(f="Tawuniya",t="Riyadh Re",c="Saudi Arabia",k="Reinsurance",e="VERIFIED",d="Tawuniya established Riyadh Re as a wholly owned reinsurer (SAR 550m capital) as mandatory domestic cession rose to 30% in 2025 — risk being pulled onshore.",s="Insurance Business / S&P summary",u="https://www.insurancebusinessmag.com/reinsurance/news/breaking-news/sandp-upgrades-saudi-re-outlook-as-mandatory-cessions-drive-accelerated-growth-558110.aspx"),
 dict(f="PIF",t="NUPCO + Lifera",c="Saudi Arabia",k="Ownership",e="VERIFIED",d="NUPCO is fully owned by PIF; Lifera is a PIF portfolio biopharmaceutical manufacturer. Capital upstream of insurers: procurement and pharma supply.",s="PIF portfolio",u="https://www.pif.gov.sa/en/our-investments/our-portfolio/the-national-unified-procurement-company/"),
 dict(f="Cigna Group (US roots)",t="Cigna Insurance Saudi Arabia",c="USA",k="Ownership",e="VERIFIED",d="Part of The Cigna Group; in 2023 first international health insurer to receive a Saudi branch licence.",s="Cigna Middle East",u="https://www.cigna-me.com/en/about-cigna-sa"),
 dict(f="Cigna Group",t="NAS Neuron (UAE TPA)",c="USA",k="Ownership",e="VERIFIED",d="Cigna led acquisition of a stake in NAS Neuron Health Services, a leading UAE TPA. Stake % not disclosed in sources checked — do not quote a figure.",s="Cigna Group leadership bio",u="https://www.thecignagroup.com/our-leaders/leadership-team/jason-sadler"),
 dict(f="Allianz Partners (Germany)",t="Nextcare (UAE/GCC TPA)",c="UAE",k="Ownership",e="VERIFIED",d="Nextcare is an Allianz Partners company operating across GCC/MEA. A reminder the map's five centres are a starting hypothesis — German capital runs a major GCC claims administrator.",s="Middle East Insurance Review awards",u="https://meinsurancereview.com/meirawards2026"),
 dict(f="Munich Re (Germany)",t="MedNet (UAE/MENA TPA)",c="UAE",k="Ownership",e="VERIFIED",d="MedNet is a fully owned Munich Re subsidiary and MENA managed-care/TPA provider, member of the group since 1997.",s="Zawya / MedNet release",u="https://www.zawya.com/en/press-release/people-in-the-news/daniel-whitehead-appointed-as-ceo-for-mednet-group-mena-to-lead-strategic-growth-and-innovation-t6wuvk9q"),
 dict(f="Lloyd's of London (UK)",t="Lloyd's Asia — Singapore",c="Singapore",k="Reinsurance",e="VERIFIED",d="Singapore is Lloyd's largest hub outside London. Caveat: a 2019 Lloyd's bulletin said Accident & Health was not then permitted under the Lloyd's Asia Scheme — recheck current permitted classes before claiming health capacity.",s="Straits Times; Lloyd's bulletin Y5268",u="https://assets.lloyds.com/media/346bc795-c7bb-4db7-ae97-c82b82ad5d35/Y5268.pdf"),
 dict(f="Singapore market",t="Regional reinsurance capacity",c="Singapore",k="Reinsurance",e="VERIFIED",d="MAS reported Singapore life, general and reinsurance premiums reached about S$78bn at end-2024, growing >8%/yr 2019–2024.",s="Asia Insurance Review (SIRC 2025, MAS keynote)",u="https://www.asiainsurancereview.com/Archives/Conference-Dailies/SIRC/SIRC2025/Day2"),
 dict(f="London + Singapore capacity",t="GCC health risk",c="UK",k="Reinsurance",e="INFERRED",d="Hypothesis only: specialty and excess health risk from GCC payers is likely placed partly through London/Singapore reinsurance channels. No treaty-level evidence in this dataset — this is the next research question, not a finding.",s="Analyst inference — no source",u=""),
 dict(f="Capital ownership",t="Member access / claims outcomes",c="UAE",k="Partnership",e="INFERRED",d="Unproven: ownership links are easy to draw but do not by themselves prove any effect on coverage, claims decisions or health outcomes. The Observatory must test this second step.",s="Analyst inference — no source",u=""),
]
nodes=[
 ("UAE","START HERE — sovereign-linked payer/provider capital",50,58,"#f59e0b"),
 ("Saudi Arabia","START HERE — state-anchored insurers + onshore reinsurance",62,72,"#22c55e"),
 ("USA","Capital source & destination: Cigna, Ardent, Cleveland Clinic model",14,30,"#60a5fa"),
 ("UK","Bupa stake in Saudi; Circle Health owned from Abu Dhabi; Lloyd's",30,14,"#c084fc"),
 ("Singapore","Reinsurance hub; Lloyd's Asia; health-class caveat applies",86,34,"#f472b6"),
 ("Germany (outside the five)","Allianz→Nextcare, Munich Re→MedNet/Daman reinsurance",44,8,"#94a3b8"),
]
html=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GCC Health Insurance Ecosystem Observatory — Capital Layer</title>
<meta name="description" content="Who funds and carries GCC health insurance risk? Verified capital, ownership and reinsurance links between UAE, Saudi Arabia, USA, UK and Singapore.">
<style>
*{{box-sizing:border-box}}body{{font-family:system-ui,-apple-system,Segoe UI,sans-serif;margin:0;background:#0b1220;color:#eef2ff;line-height:1.55}}
main{{max-width:1080px;margin:auto;padding:40px 20px 70px}}h1{{font-size:clamp(30px,5vw,52px);line-height:1.08;margin:.2em 0}}
.sub{{color:#a5b4fc;font-size:19px}}.card{{background:#141f38;border:1px solid #26355c;padding:20px;border-radius:16px;margin:16px 0}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}}
button,select,input{{background:#1e2b4d;color:#fff;border:1px solid #3b4f85;border-radius:999px;padding:8px 14px;margin:4px;cursor:pointer}}
button.on{{background:#f59e0b;color:#111;border-color:#f59e0b}}
.badge{{font-size:11px;font-weight:800;letter-spacing:.06em;padding:3px 8px;border-radius:999px}}
.VERIFIED{{background:#14532d;color:#86efac}}.ANNOUNCED{{background:#713f12;color:#fde68a}}.INFERRED{{background:#581c87;color:#e9d5ff}}
a{{color:#7dd3fc}}svg{{width:100%;height:auto;background:#0e1830;border-radius:16px;border:1px solid #26355c}}
.node{{cursor:pointer}}.node circle{{stroke:#fff;stroke-width:1.5}}.node text{{fill:#fff;font-size:13px;font-weight:700;text-anchor:middle}}
.edge{{stroke:#475569;stroke-width:1.4;opacity:.65}}.edge.hl{{stroke:#f59e0b;stroke-width:3;opacity:1}}
small{{color:#94a3b8}}.quote{{font-size:20px;font-style:italic;color:#fde68a}}
table{{width:100%;border-collapse:collapse}}td,th{{padding:10px;border-bottom:1px solid #26355c;text-align:left;vertical-align:top}}
@media(max-width:640px){{td:nth-child(3){{display:none}}}}
</style></head><body><main>
<p class="sub">GCC HEALTH INSURANCE ECOSYSTEM OBSERVATORY · CAPITAL LAYER v1</p>
<h1>Who funds and carries GCC health insurance risk?</h1>
<p>Five wealth centres from the article <em>Where Will the World's Wealth Move in 2027?</em> — UAE, Saudi Arabia, USA, UK, Singapore — treated as a starting hypothesis, not proof. We start where the evidence is densest: <strong>UAE and Saudi Arabia</strong>, and trace capital outward. Germany appears anyway, because the evidence put it there.</p>
<p class="quote">“The true measure of wealth is how many generations can benefit from the decisions you make today.”</p>

<div class="card"><h2>Interactive map — click a centre</h2>
<svg id="map" viewBox="0 0 1000 520" role="img" aria-label="Schematic network map of five wealth centres"></svg>
<p id="detail"><small>Schematic network, not geographic. Click a centre to highlight its verified links below.</small></p></div>

<div class="card"><h2>Evidence standard</h2><div class="grid">
<div><span class="badge VERIFIED">VERIFIED</span><p>Completed transaction, disclosed holding, or official statement, with source.</p></div>
<div><span class="badge ANNOUNCED">ANNOUNCED</span><p>Agreement/intention announced; completion or current status not independently confirmed here.</p></div>
<div><span class="badge INFERRED">INFERRED</span><p>Analyst hypothesis. Labelled, never dressed as a finding.</p></div></div></div>

<div class="card"><h2>Capital links ({len(edges)})</h2>
<div id="filters"></div>
<input id="q" type="search" placeholder="Search actor, e.g. PIF, Bupa, Munich" style="border-radius:10px;width:min(420px,100%)">
<div style="overflow-x:auto"><table><thead><tr><th>Link</th><th>Evidence</th><th>What it means</th><th>Source</th></tr></thead><tbody id="rows"></tbody></table></div></div>

<div class="grid">
<div class="card"><h2>Layer 1 — Observatory</h2><p>Insurers, TPAs, regulators, providers: Daman, Tawuniya, Bupa Arabia, Nextcare, NAS Neuron, MedNet, SEHA, M42.</p></div>
<div class="card"><h2>Layer 2 — Capital</h2><p>Who owns, funds and reinsures them: ADQ, Mubadala, PIF, GOSI, Bupa, Cigna, Allianz, Munich Re, Lloyd's.</p></div>
<div class="card"><h2>The open question</h2><p>Does who carries the risk change what members can access? Ownership is mapped. The effect on coverage and claims is <span class="badge INFERRED">INFERRED</span> until tested.</p></div>
</div>

<div class="card"><h2>What this v1 does not claim</h2><ul>
<li>No treaty-level reinsurance placements are shown — none were verified in public sources checked.</li>
<li>Stake percentages are as dated in their sources; recheck before quoting.</li>
<li>Singapore health-reinsurance capacity is not asserted: Lloyd's Asia permitted classes need current confirmation.</li>
<li>Next: 30 capital actors with a public source each, then five user interviews — intelligence product first, no fund.</li></ul>
<p><small>Compiled 31 Dec 2026 from public sources linked in the table. Research output, not investment or insurance advice.</small></p></div>
</main>
<script>
const EDGES={json.dumps(edges)}, NODES={json.dumps(nodes)};
const svg=document.getElementById('map'), NS='http://www.w3.org/2000/svg';
const pos={{}}; NODES.forEach(n=>pos[n[0]]=[n[2]*10,n[3]*5.2]);
// schematic links centre-to-centre
[['UAE','UK'],['UAE','USA'],['Saudi Arabia','UK'],['Saudi Arabia','USA'],['UK','Singapore'],['UAE','Saudi Arabia'],['Germany (outside the five)','UAE']].forEach(([a,b])=>{{
 const l=document.createElementNS(NS,'line');l.setAttribute('x1',pos[a][0]);l.setAttribute('y1',pos[a][1]);l.setAttribute('x2',pos[b][0]);l.setAttribute('y2',pos[b][1]);l.setAttribute('class','edge');l.dataset.a=a;l.dataset.b=b;svg.appendChild(l);}});
NODES.forEach(n=>{{const g=document.createElementNS(NS,'g');g.setAttribute('class','node');
 const c=document.createElementNS(NS,'circle');c.setAttribute('cx',pos[n[0]][0]);c.setAttribute('cy',pos[n[0]][1]);c.setAttribute('r',34);c.setAttribute('fill',n[4]);g.appendChild(c);
 const t=document.createElementNS(NS,'text');t.setAttribute('x',pos[n[0]][0]);t.setAttribute('y',pos[n[0]][1]+52);t.textContent=n[0];g.appendChild(t);
 g.onclick=()=>select(n);svg.appendChild(g);}});
let centre='All',ev='All';
function select(n){{centre=n[0].startsWith('Germany')?'UAE':n[0];
 document.getElementById('detail').innerHTML='<strong>'+n[0]+'</strong> — '+n[1];
 document.querySelectorAll('.edge').forEach(l=>l.classList.toggle('hl',l.dataset.a===n[0]||l.dataset.b===n[0]));render();}}
const F=document.getElementById('filters');
['All','UAE','Saudi Arabia','USA','UK','Singapore'].forEach(c=>{{const b=document.createElement('button');b.textContent=c;b.onclick=()=>{{centre=c;render()}};F.appendChild(b)}});
['All','VERIFIED','ANNOUNCED','INFERRED'].forEach(c=>{{const b=document.createElement('button');b.textContent=c;b.onclick=()=>{{ev=c;render()}};F.appendChild(b)}});
document.getElementById('q').oninput=render;
function render(){{const q=document.getElementById('q').value.toLowerCase();
 document.querySelectorAll('#filters button').forEach(b=>b.classList.toggle('on',b.textContent===centre||b.textContent===ev));
 document.getElementById('rows').innerHTML=EDGES.filter(e=>(centre==='All'||e.c===centre)&&(ev==='All'||e.e===ev)&&(!q||JSON.stringify(e).toLowerCase().includes(q)))
 .map(e=>`<tr><td><strong>${{e.f}}</strong> → ${{e.t}}<br><small>${{e.c}} · ${{e.k}}</small></td><td><span class="badge ${{e.e}}">${{e.e}}</span></td><td>${{e.d}}</td><td>${{e.u?`<a href="${{e.u}}" target="_blank" rel="noopener">${{e.s}}</a>`:e.s}}</td></tr>`).join('')||'<tr><td colspan="4">No links match.</td></tr>';}}
render();
</script></body></html>"""
pathlib.Path(__file__).with_name('index.html').write_text(html)
pathlib.Path(__file__).with_name('data.json').write_text(json.dumps(edges,indent=2))
pathlib.Path(__file__).with_name('README.md').write_text("# GCC Health Insurance Ecosystem Observatory — Capital Layer\n\nWho funds and carries GCC health insurance risk? Interactive map of verified capital, ownership and reinsurance links: UAE & Saudi Arabia first, traced to USA, UK, Singapore (and Germany where evidence leads). Every link labelled VERIFIED / ANNOUNCED / INFERRED with a public source. Live: https://gcc-observatory-capital-layer.vercel.app\n")
print(len(html), len(edges))
