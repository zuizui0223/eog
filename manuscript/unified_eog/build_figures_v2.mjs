// Deterministic V2 figures from frozen figure data. Node standard library.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
function buildFiguresV2(d){
 const ink="#243744",gray="#586A75",blue="#386C9C",teal="#25806F",red="#B45750",gold="#A87026",light="#E5EBEE",pale="#F5F7F8",white="#FFFFFF";
 const esc=x=>String(x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
 const txt=(x,y,s,size=18,o={})=>`<text x="${x}" y="${y}" font-size="${size}" fill="${o.fill||ink}" text-anchor="${o.anchor||"start"}" font-weight="${o.bold?600:400}">${esc(s)}</text>`;
 const title=(x,y,s)=>txt(x,y,s,22,{bold:true});
 const note=(x,y,s)=>txt(x,y,s,16,{fill:gray});
 const rect=(x,y,w,h,fill=pale,stroke=light,r=4)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" stroke="${stroke}"/>`;
 const bar=(x,y,w,h,c)=>rect(x,y,w,h,c,"none",1);
 const line=(x,y,X,Y,c=gray,w=1.5,dash="")=>`<line x1="${x}" y1="${y}" x2="${X}" y2="${Y}" stroke="${c}" stroke-width="${w}" ${dash?`stroke-dasharray="${dash}"`:""}/>`;
 const arr=(x,y,X,Y)=>`<path d="M${x},${y} L${X},${Y}" stroke="${gray}" stroke-width="2.2" fill="none" marker-end="url(#arrow)"/>`;
 const dot=(x,y,r,c)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`;
 const node=(x,y,s,c)=>dot(x,y,18,c)+txt(x,y+6,s,17,{anchor:"middle",bold:true,fill:white});
 const legend=(x,y,s,c)=>bar(x,y-14,17,17,c)+txt(x+24,y,s,17);
 const svg=(w,h,t,s)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" role="img" aria-label="${esc(t)}"><title>${esc(t)}</title><defs><marker id="arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="${gray}"/></marker></defs><rect width="100%" height="100%" fill="white"/><g font-family="Arial, Helvetica, sans-serif">${s}</g></svg>\n`;
 const out={};
 {
 let s=title(25,36,"a  Similar endpoint environments do not establish a feasible route")+title(35,78,"Environmental feature space")+title(635,78,"Geographic transition graph");
 s+=rect(35,94,540,176,white,light)+rect(625,94,540,176,white,light)+line(80,225,530,225)+line(80,120,80,225)+note(90,119,"Feature 2")+note(95,249,"Environmental coordinate");
 s+=dot(170,180,17,blue)+dot(182,180,11,teal)+txt(176,153,"A, B",19,{anchor:"middle",bold:true})+dot(460,180,16,gold)+txt(460,153,"X",19,{anchor:"middle",bold:true})+line(200,180,436,180,gray,2,"5 5")+txt(318,204,"Large intermediate gap",16,{anchor:"middle"});
 s+=node(690,180,"A",blue)+node(895,180,"X",gold)+node(1095,180,"B",teal)+arr(712,180,873,180)+arr(917,180,1073,180)+txt(790,152,"Transition 1",17,{anchor:"middle"})+txt(995,152,"Transition 2",17,{anchor:"middle"})+note(645,249,"Local viability is not route feasibility.");
 s+=title(25,310,"b  One observation-conditioned framework, distinct outputs");
 s+=rect(25,371,245,90,pale,light)+txt(147,405,"Positive evidence",20,{anchor:"middle",bold:true})+txt(147,433,"Fixed source and rules",16,{anchor:"middle",fill:gray});
 s+=arr(276,416,327,416)+rect(335,371,290,90,pale,light)+txt(480,405,"Feasible worlds",20,{anchor:"middle",bold:true})+txt(480,433,"Whole-world compatibility",16,{anchor:"middle",fill:gray});
 s+=arr(631,416,755,362)+arr(631,416,755,470);
 s+=rect(765,325,407,75,"#E0F0EA",teal)+txt(968,354,"Minimum requirements",20,{anchor:"middle",bold:true})+txt(968,381,"Joint Pareto boundary",16,{anchor:"middle",fill:gray});
 s+=rect(765,432,407,75,pale,light)+txt(968,461,"Target projections",20,{anchor:"middle",bold:true})+txt(968,488,"Future, history, actions",16,{anchor:"middle",fill:gray});
 s+=note(25,547,"Schematic only: compatibility does not identify a historical route or an occupancy probability.");
 out["figure_1.svg"]=svg(1200,570,"Environmental geometry and joint inference",s);
 }
 {
 let s=title(25,36,"a  Minimum required relaxation: joint, non-dominated increments")+note(25,65,"Baseline: 10 km geographic step, 1 environmental unit, barrier permission 0.");
 const headings=["Fixed source","Additional positive","Some hypothesis","Every hypothesis"];
 const subs=["Positives A, B","Positives A, B, C","Source × graph alternatives","Source × graph alternatives"];
 const f=[d.f2.base_frontier,d.f2.added_positive_frontier,d.f2.some_frontier,d.f2.all_frontier];
 f.forEach((rows,i)=>{let x=25+i*294;s+=rect(x,91,275,240,white,light)+txt(x+13,120,headings[i],20,{bold:true})+note(x+13,143,subs[i]);
 ["+km","+env.","+bar."].forEach((q,j)=>s+=txt(x+46+j*90,174,q,17,{anchor:"middle",bold:true}));
 rows.forEach((r,k)=>{let y=188+k*40;s+=rect(x+12,y,251,33,i===3?"#E0F0EA":pale,"none");r.forEach((n,j)=>s+=txt(x+46+j*90,y+24,n,19,{anchor:"middle",bold:n>0,fill:n>0?blue:gray}));});
 s+=txt(x+13,316,["7/8 feasible","10 → 7 of 12 feasible","Union, then Pareto","Intersection, then Pareto"][i],15,{fill:gray});});
 s+=txt(25,365,"The first frontier has three zero coordinate minima, but the joint zero vector is infeasible.",19,{bold:true});
 s+=line(25,385,1175,385,light,2)+title(25,421,"b  Alternative origins create a horizon-dependent ambiguity interval");
 const X=54,A=275,B=531,Z=746,Y=486;
 s+=bar(X,Y,A-X,31,light)+bar(A,Y,B-A,31,gold)+bar(B,Y,Z-B,31,teal);
 s+=txt((X+A)/2,Y+22,"Neither feasible",17,{anchor:"middle"})+txt((A+B)/2,Y+22,"Some, not all",18,{anchor:"middle",bold:true,fill:white})+txt((B+Z)/2,Y+22,"All feasible",18,{anchor:"middle",bold:true,fill:white});
 [A,B].forEach(x=>s+=line(x,Y-14,x,Y+42));s+=txt(A,Y-24,"Min. source hops",16,{anchor:"middle"})+txt(B,Y-24,"Max. source hops",16,{anchor:"middle"})+arr(X,546,Z+8,546)+note(X,573,"Horizon H (schematic; finite extrema)");
 s+=rect(785,445,390,141,pale,light)+txt(800,476,`${d.f2.hop.increasing}/${d.f2.hop.panels} panels`,25,{bold:true,fill:blue})+txt(800,505,"Ambiguity rises at an interior horizon.",16)+txt(800,531,"Cycle "+d.f2.hop.mean.directed_cycle.toFixed(3)+" vs star "+d.f2.hop.mean.star.toFixed(3)+" hops",17)+txt(800,560,"Predicted cycle > star: refuted.",17,{bold:true,fill:red});
 out["figure_2.svg"]=svg(1200,608,"Minimum relaxation and source ambiguity",s);
 }
 {
 let s=title(25,36,"a  Matched present and future targets")+title(635,36,"b  Unresolved present states (743)");
 const labs=["Present BAM state","Three exact release maps","Three binary release responses"];
 d.f3.counts.forEach((n,i)=>{let y=75+i*76;s+=txt(25,y,labs[i],19,{bold:true})+bar(25,y+13,485,23,light)+bar(25,y+13,485*n/d.f3.denominator,23,teal)+txt(525,y+31,n,20,{bold:true});});
 let x=635;const cs=[teal,blue,red];d.f3.unresolved_counts.forEach((n,i)=>{let w=540*n/743;s+=bar(x,73,w,40,cs[i])+txt(x+w/2,101,n,19,{anchor:"middle",bold:true,fill:white});x+=w;});
 ["Exact maps agree","Maps differ, binary responses agree","Binary response disagreement"].forEach((l,i)=>s+=legend(635,150+i*39,l,cs[i]));
 s+=note(25,310,"Same 768 generating truth cases, not accuracy.")+line(25,330,1175,330,light,2)+title(25,366,"c  Binary release identification under expanded world families");
 const col=[blue,teal,red];d.f3.release_identification.forEach((rows,i)=>{let x=25+i*390;s+=txt(x,398,"Release "+d.f3.release_axes[i],19,{bold:true});rows.forEach((n,j)=>{let y=408+j*40;s+=bar(x,y,300,24,light)+bar(x,y,300*n/768,24,col[j])+txt(x+311,y+19,n,18,{bold:true});});});
 ["64 worlds","2,592 worlds","Unrestricted decompositions"].forEach((l,i)=>s+=legend(25+i*380,553,l,col[i]));
 out["figure_3.svg"]=svg(1200,578,"Target identification and universe sensitivity",s);
 }
 {
 let s=title(25,36,"a  Exact map versus direction of span change")+title(650,36,"b  Same source count, different functions")+note(25,65,"129 unique same-G fibres; idealised releases.")+note(650,65,"384 directed synthetic landscapes; two sources.");
 d.f4.geometry.counts.forEach((v,i)=>{let y=96+i*70;s+=txt(25,y+18,["A","B","M"][i],19,{bold:true});v.forEach((n,j)=>{let yy=y+j*28;s+=bar(65,yy,475,20,light)+bar(65,yy,475*n/129,20,[blue,teal][j])+txt(551,yy+16,n,18,{bold:true});});});
 s+=legend(25,330,"Exact map",blue)+legend(220,330,"Span direction",teal)+txt(25,361,`${d.f4.geometry.opposite_M}/129 M-release fibres allow both span signs.`,17,{fill:red,bold:true});
 const p=d.f4.placement;
 [["Reachable coverage","coverage"],["Worst-source-loss retention","worst_source_loss_retention"]].forEach(([l,k],i)=>{let y=104+i*116;s+=txt(650,y,l,19,{bold:true});[p.clustered[k],p.dispersed[k]].forEach((v,j)=>{let yy=y+13+31*j;s+=bar(650,yy,390,22,light)+bar(650,yy,390*v,22,[blue,gold][j])+txt(1053,yy+18,v.toFixed(3),18,{bold:true});});});
 s+=legend(650,330,"Clustered",blue)+legend(830,330,"Dispersed",gold)+txt(650,361,`Coverage–insurance trade-off: ${p.tradeoff}/${p.denominator}`,17,{bold:true});
 s+=line(25,385,1175,385,light,2)+title(25,423,"c  Identical present states can conceal a latent response parameter");
 s+=rect(25,448,320,96,pale,light)+txt(185,483,`${d.f4.dormant.W1_same_G_parameter_worlds} parameter worlds`,24,{anchor:"middle",bold:true})+txt(185,513,`Same G: ${d.f4.dormant.G_count} nodes`,18,{anchor:"middle"});
 s+=arr(351,496,398,496)+rect(410,448,280,96,"#E0F0EA",teal)+txt(550,483,"One current BAM state",21,{anchor:"middle",bold:true})+txt(550,513,"A, B, M and arrival state",16,{anchor:"middle"});
 s+=arr(696,496,758,469)+arr(696,496,758,527)+rect(770,446,402,45,"#F8E9E7",red)+rect(770,505,402,45,"#E0F0EA",teal)+txt(971,474,"Climate shift: net range loss",19,{anchor:"middle",bold:true})+txt(971,533,"Climate shift: no net range loss",19,{anchor:"middle",bold:true});
 s+=note(25,582,"Different designs and estimands; structural reachability is not demographic persistence.");
 out["figure_4.svg"]=svg(1200,607,"Geometry, source placement and dormant parameters",s);
 }
 {
 let s=title(25,36,"a  Each world has a route, but no shared route")+title(622,36,"b  Worst time allocation can be interior");
 for(let i=0;i<2;i++){let y=94+i*90;s+=txt(25,y+6,"World "+(i+1),18,{bold:true})+node(170,y,"A",blue)+node(325,y,i===0?"X":"Y",gold)+node(510,y,"B",teal)+arr(192,y,303,y)+arr(347,y,488,y);}
 s+=txt(25,242,"All worlds reachable; no common complete path.",18,{bold:true})+txt(25,271,"Restoring both intermediate sites restores robustness;",17)+txt(25,294,"removing either destroys robustness, not possibility.",17)+note(25,324,"Constructed split-world witness; no edge splicing.");
 const x0=692,x1=1158,y0=72,y1=285,xf=w=>x0+(x1-x0)*(w-1)/2,yf=v=>y1-(y1-y0)*(v-1)/2;
 [1,1.5,2,2.5,3].forEach(v=>{s+=line(x0,yf(v),x1,yf(v),light)+txt(x0-9,yf(v)+6,v,15,{anchor:"end"});});
 [1,2,3].forEach(w=>{s+=line(xf(w),y1,xf(w),y1+7)+txt(xf(w),y1+27,w,16,{anchor:"middle"});});
 s+=line(x0,y0,x0,y1)+line(x0,y1,x1,y1)+`<text transform="translate(642 179) rotate(-90)" font-size="17" fill="${ink}" text-anchor="middle">Required capacity</text>`;
 const [p,q]=d.f5.schedule.demand_vectors;
 const f1=w=>Math.max(p[0]/w,p[1]/(4-w)),f2=w=>Math.max(q[0]/w,q[1]/(4-w));
 const curve=(f,c,width,dash)=>`<path d="${Array.from({length:121},(_,i)=>{let w=1+i/60;return (i?"L":"M")+xf(w).toFixed(3)+","+yf(f(w)).toFixed(3)}).join(" ")}" stroke="${c}" stroke-width="${width}" fill="none" ${dash?'stroke-dasharray="7 5"':""}/>`;
 s+=curve(f1,blue,2,true)+curve(f2,gold,2,true)+curve(w=>Math.min(f1(w),f2(w)),teal,3.4,false)+dot(xf(2),yf(1.5),5,teal)+txt(xf(2),yf(1.5)-13,"1.5",18,{anchor:"middle",bold:true})+txt(925,340,"First-period duration (total = 4)",17,{anchor:"middle"})+note(625,366,"Dashed: fixed paths. Solid: schedule-specific best path.");
 s+=line(25,390,1175,390,light,2)+title(25,427,"c  Minimum cuts, restoration and common action cost");
 const c=d.f5.cuts,r=d.f5.repair,k=d.f5.cost;
 const cards=[["All-support cuts",`${c.min_size[1]+c.min_size[2]}/${c.possible}`,"need ≥2 sites to eliminate support",`${c.uncuttable}/${c.possible} have no allowed cut`],["All-world repair",`${r.greater}/${r.eligible}`,"need more sites than destruction",`${r.intact_infeasible}/${r.total} intact-infeasible`],[`${k.sites}-site gateway witness`,`${k.possible} vs ${k.robust}`,"possible vs all-world minimum cost","Hypothetical integer action costs"]];
 cards.forEach(([a,b,c,d],i)=>{let x=25+i*390;s+=rect(x,450,370,176,white,light)+txt(x+15,480,a,20,{bold:true})+txt(x+15,517,b,29,{bold:true,fill:i===1?teal:blue})+txt(x+15,543,c,16)+txt(x+15,581,d,16,{fill:i===1?red:gray});});
 s+=note(25,657,"Separate finite panels; no actual ecological recovery, animal foresight or monetary cost is measured.");
 out["figure_5.svg"]=svg(1200,681,"Coherent paths, time, loss and repair",s);
 }
 {
 let s=title(25,36,"a  Is full present-state information sufficient?")+title(650,36,"b  Exact parameter-assay burden");
 d.f6.transformations.forEach((l,i)=>{let y=76+i*70,a=d.f6.present_state_resolvable[i],b=d.f6.present_state_insufficient[i];s+=txt(25,y,l,19,{bold:true})+bar(25,y+13,430,25,light)+bar(25,y+13,430*a/270,25,teal)+bar(25+430*a/270,y+13,430*b/270,25,red)+txt(467,y+33,`${a} + ${b}`,18,{bold:true});});
 s+=legend(25,305,"Resolvable",teal)+legend(210,305,"Insufficient even with full state",red)+note(25,335,"Among unresolved binary truth cases in expanded family.");
 [["Climate maximum",d.f6.parameter_maxima[0]],["Biotic maximum",d.f6.parameter_maxima[1]],["Restoration maximum",d.f6.parameter_maxima[2]],["Full-world median",d.f6.full_parameter_median]].forEach(([l,v],i)=>{let y=76+i*58;s+=txt(650,y,l,18,{bold:true})+bar(650,y+11,420,21,light)+bar(650,y+11,420*v/7,21,i===3?gray:blue)+txt(1083,y+27,v,18,{bold:true});});
 s+=note(650,335,"Target maxima vs full-world median; unit assays.");
 s+=line(25,359,1175,359,light,2)+title(25,398,"c  Observation-process and time-cutoff limits");
 const a=d.f6.assay_risk,o=d.f6.cutoff;
 s+=rect(25,420,550,194,pale,light)+txt(40,450,"Full-support random assay error",20,{bold:true})+txt(40,483,`${a.exact}/${a.unresolved} exact separation`,24,{bold:true,fill:red})+txt(40,515,`${a.risk}/${a.unresolved} cross pairwise 5% risk bound`,22,{bold:true,fill:teal})+txt(40,548,`${a.calibration_saving}/${a.unresolved} strict calibration cost saving`,18)+note(40,585,"Finite repeated assays: low risk ≠ exact identification.");
 s+=rect(600,420,575,194,white,light)+txt(615,450,`Cutoff t=2 → target t=5 (${o.uncertain} uncertain cases)`,19,{bold:true})+txt(615,482,"Policy",16,{bold:true})+txt(971,482,"Opportunity",16,{anchor:"middle",bold:true})+txt(1120,482,"Information",16,{anchor:"middle",bold:true});
 [["Source-blind random",o.random],["Cutoff-aware confluence",o.confluence]].forEach(([l,v],i)=>{let y=497+i*41;s+=rect(614,y,547,34,pale,"none")+txt(625,y+23,l,17)+txt(971,y+23,v[0],19,{anchor:"middle",bold:true,fill:blue})+txt(1120,y+23,v[1],19,{anchor:"middle",bold:true,fill:teal});});
 s+=note(615,604,"Post-result diagnostic; potential availability, not an observed tag.")+note(25,648,"Evidence value depends on the target, observation channel and decision-time information.");
 out["figure_6.svg"]=svg(1200,673,"Target-specific evidence and observation limits",s);
 }
 return out;
}
const here=path.dirname(fileURLToPath(import.meta.url));
const data=JSON.parse(fs.readFileSync(path.join(here,'FIGURE_DATA_V2.json'),'utf8'));
const dir=path.join(here,'figures_v2');
const check=process.argv.includes('--check');
if(!check)fs.mkdirSync(dir,{recursive:true});
for(const [name,s] of Object.entries(buildFiguresV2(data))){const p=path.join(dir,name);if(check){if(fs.readFileSync(p,'utf8')!==s)throw Error(name+' differs');}else fs.writeFileSync(p,s);}
console.log('Six V2 figures '+(check?'replayed exactly':'generated'));
