// Deterministic SVG figures from frozen source-derived data.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
function buildFigures(d){
  const ink="#263746",muted="#576977",teal="#2A806F",blue="#527CA8",amber="#BD8751",rose="#AD655F",pale="#E8EEF2",light="#F5F7F8";
  const esc=x=>String(x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
  const txt=(x,y,t,size=16,opt={})=>`<text x="${x}" y="${y}" font-size="${size}" fill="${opt.fill||ink}" text-anchor="${opt.anchor||"start"}" font-weight="${opt.bold?600:400}">${esc(t)}</text>`;
  const line=(x,y,x2,y2,c=muted,w=1,dash="")=>`<line x1="${x}" y1="${y}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="${w}" ${dash?`stroke-dasharray="${dash}"`:""}/>`;
  const rect=(x,y,w,h,c,stroke="none",r=3)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}" stroke="${stroke}"/>`;
  const circle=(x,y,r,c,stroke="none")=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="${stroke}"/>`;
  const arrow=(x,y,X,Y,c=muted)=>`<path d="M${x},${y} L${X},${Y}" stroke="${c}" stroke-width="1.8" fill="none" marker-end="url(#arrow)"/>`;
  const start=(width,height,label)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" aria-label="${esc(label)}"><title>${esc(label)}</title><defs><marker id="arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L8,4 L0,8Z" fill="${muted}"/></marker></defs><rect width="100%" height="100%" fill="white"/><g font-family="Arial, Helvetica, sans-serif">`;
  const end="</g></svg>\n";
  const fig={};
  const heading=(x,y,s)=>txt(x,y,s,18,{bold:true});
  // Fig. 1: explicit schematic, no implied frequency or sample.
  let s=start(960,420,"Schematic of evidence-conditioned present states and future targets");
  s+=heading(24,32,"a  From ecological worlds to observations")+heading(24,213,"b  From compatible worlds to a specified future response");
  for(let i=0;i<3;i++){const x=34+i*207; s+=rect(x,56,172,90,light,muted,6)+txt(x+86,83,`World ${i+1}`,16,{anchor:"middle",bold:true})+txt(x+86,108,["A₁, B₁, M₁","A₂, B₂, M₂","A₃, B₃, M₃"][i],15,{anchor:"middle"})+txt(x+86,131,"Distinct mechanism",12,{anchor:"middle",fill:muted})+arrow(x+86,146,720,126);}
  s+=rect(738,72,195,98,"#E0F0EA",teal,6)+txt(835,104,"Same observed G",17,{bold:true,anchor:"middle"})+txt(835,128,"Compatible worlds",14,{anchor:"middle"})+txt(835,149,"remain unresolved",13,{anchor:"middle"});
  s+=rect(34,240,222,137,light,muted,6)+txt(145,266,"Surviving worlds",16,{bold:true,anchor:"middle"});
  for(let i=0;i<3;i++)s+=circle(82+63*i,305,18,[blue,teal,amber][i])+txt(82+63*i,310,`w${i+1}`,13,{fill:"white",anchor:"middle",bold:true});
  s+=txt(145,355,"Apply the same change a",13,{anchor:"middle",fill:muted});
  s+=arrow(256,285,315,285)+arrow(256,335,315,335);
  s+=rect(330,237,280,70,"#E0F0EA",teal,6)+txt(470,260,"Target agrees",16,{bold:true,anchor:"middle"})+txt(470,283,"T(w₁) = T(w₂) = T(w₃)",16,{anchor:"middle"});
  s+=rect(330,316,280,70,"#F7E9E4",rose,6)+txt(470,339,"Target disagrees",16,{bold:true,anchor:"middle"})+txt(470,362,"T(w₁) ≠ T(w₂)",16,{anchor:"middle"});
  s+=arrow(610,272,661,272)+arrow(610,351,661,351);
  s+=txt(677,267,"Report agreement",16,{bold:true})+txt(677,288,"conditional on the family",13,{fill:muted})+txt(677,346,"Seek discriminating evidence",15,{bold:true})+txt(677,367,"or retain unresolved alternatives",13,{fill:muted});
  fig["figure_1.svg"]=s+end;
  // Fig. 2: evidence ladder, raw counts + separate stochastic check.
  s=start(960,438,"BAM-state identification by evidence stage");
  s+=heading(25,32,"a  Deterministic evidence ladder");
  const bar0=220, bw=480;
  for(let i=0;i<d.f2.stages.length;i++){const y=64+43*i,v=d.f2.stage_counts[i];s+=txt(25,y+17,d.f2.stages[i],15)+rect(bar0,y,bw,22,pale)+rect(bar0,y,bw*v/768,22,teal)+txt(bar0+bw*v/768+8,y+17,String(v),14,{bold:true});}
  s+=line(bar0,376,bar0+bw,376);
  for(const n of [0,192,384,576,768]){const x=bar0+bw*n/768;s+=line(x,376,x,382)+txt(x,400,n,12,{anchor:"middle"});}
  s+=txt(460,422,"Identified truth cases (n = 768)",15,{anchor:"middle"});
  s+=line(750,42,750,385,pale,2)+heading(771,63,"b  Other audits")+txt(771,106,`${d.f2.temporal_strict_gain}/${d.f2.stochastic_runs}`,29,{bold:true,fill:blue})+txt(771,130,"Stochastic runs with",13)+txt(771,149,"strict timing gain",13)+txt(771,205,`${d.f2.nested_support_pairs}/${d.f2.nested_support_pairs}`,29,{bold:true,fill:muted})+txt(771,229,"Nested-support pairs",13)+txt(771,248,"satisfying set ordering",13)+txt(771,290,"Different denominators;",12,{fill:muted})+txt(771,307,"not independent evidence",12,{fill:muted})+txt(771,324,"for the ladder.",12,{fill:muted});
  fig["figure_2.svg"]=s+end;
  // Fig. 3: joint comparison + decomposition
  s=start(960,350,"Present mechanism, future maps and binary response identification");
  s+=heading(25,32,"a  Same 768 truth cases")+heading(515,32,"b  743 unresolved current states");
  const l3=["Present BAM state","Joint future maps","Joint binary responses"];
  for(let i=0;i<3;i++){const y=68+78*i,n=d.f3.counts[i];s+=txt(25,y,l3[i],15,{bold:true})+rect(25,y+12,410,23,pale)+rect(25,y+12,410*n/768,23,teal)+txt(450,y+29,`${n}`,16,{bold:true});}
  s+=txt(25,318,"Idealised release of A, B and M; all three jointly",12,{fill:muted})+line(487,45,487,320,pale,2);
  let xx=515;const colors=[teal,blue,rose],names=["Exact maps invariant","Maps differ; binary responses agree","Binary response disagreement"];
  for(let i=0;i<3;i++){let w=415*d.f3.unresolved_counts[i]/743;s+=rect(xx,66,w,40,colors[i],"none",0)+txt(xx+w/2,91,d.f3.unresolved_counts[i],15,{anchor:"middle",fill:"white",bold:true});xx+=w;}
  for(let i=0;i<3;i++){let y=145+51*i;s+=rect(515,y-13,15,15,colors[i])+txt(540,y,names[i],14)+txt(540,y+20,`${(100*d.f3.unresolved_counts[i]/743).toFixed(1)}%`,13,{fill:muted});}
  s+=txt(515,318,"Both panels reuse the same generating truth cases.",12,{fill:muted});
  fig["figure_3.svg"]=s+end;
  // Fig. 4: grouped bars with exact denominators and bottom dormant alias.
  s=start(960,500,"World family expansion and a dormant present-state alias");
  s+=heading(25,32,"a  Idealised release")+heading(500,32,"b  Structured environmental change");
  const chart=(x,y,width,labels,series,colors)=>{
    let t="";const height=185,step=width/labels.length,base=y+height;
    for(let k of [0,384,768]){let yy=base-height*k/768;t+=line(x,yy,x+width,yy,pale,1)+txt(x-6,yy+4,k,11,{anchor:"end"});}
    labels.forEach((label,i)=>{let gx=x+step*(i+.5),ww=Math.min(26,step/(series[i].length+1.2));series[i].forEach((n,j)=>{let bx=gx+(j-(series[i].length-1)/2)*ww-ww*.44;let h=height*n/768;t+=rect(bx,base-h,ww*.88,h,colors[j],"none",1)+txt(bx+ww*.44,base-h-5,n,11,{anchor:"middle",bold:true});});t+=txt(gx,base+20,label,12,{anchor:"middle"});});return t;
  };
  s+=chart(62,64,394,d.f4.release_axes,d.f4.release_identification,[blue,teal,rose])+chart(532,64,400,["Climate","Biotic","Restoration"],d.f4.structured_identification,[blue,teal]);
  s+=txt(25,58,"Identified cases (n = 768)",11,{fill:muted})+txt(500,58,"Identified cases (n = 768)",11,{fill:muted});
  for(const [i,l] of ["64 worlds","2,592 worlds","Unrestricted"].entries()){const x=60+i*134;s+=rect(x,291,12,12,[blue,teal,rose][i])+txt(x+18,302,l,12);}
  s+=txt(531,302,"W₀ and W₁ share the original 768 truth cases.",12,{fill:muted});
  s+=line(25,325,935,325,pale,2)+heading(25,353,"c  Dormant niche parameter: one present state, two futures");
  s+=rect(35,374,245,85,light,muted,5)+txt(158,402,`${d.f4.dormant.W1_same_G_parameter_worlds} parameter worlds`,17,{anchor:"middle",bold:true})+txt(158,427,`Same G (${d.f4.dormant.G_count} nodes)`,14,{anchor:"middle"});
  s+=arrow(280,416,325,416)+rect(337,374,230,85,"#E0F0EA",teal,5)+txt(452,402,"1 current BAM state",17,{anchor:"middle",bold:true})+txt(452,427,"A, B, M and arrival state",13,{anchor:"middle"});
  s+=arrow(567,411,626,392)+arrow(567,421,626,452)+rect(640,371,290,40,"#F7E9E4",rose,5)+rect(640,432,290,40,"#E0F0EA",teal,5)+txt(785,396,"Climate shift: net loss",15,{anchor:"middle",bold:true})+txt(785,457,"Climate shift: no net loss",15,{anchor:"middle",bold:true});
  fig["figure_4.svg"]=s+end;
  // Fig. 5: topology schematic and exact envelope of path capacity.
  s=start(960,440,"Equal accessibility can conceal different topology and temporal capacity");
  s+=heading(25,32,"a  Equal static support, different transition graphs")+heading(500,32,"b  Fixed total time, alternative paths");
  const X=48; for(let i=0;i<7;i++){let x=X+i*62;if(i<6)s+=line(x,86,x+62,86,blue,2);s+=circle(x,86,10,i===0?teal:blue);}
  s+=txt(25,61,"Chain (schematic)",14,{bold:true});
  const cx=234,cy=207;for(let i=0;i<6;i++){let a=2*Math.PI*i/6,x=cx+77*Math.cos(a),y=cy+55*Math.sin(a);s+=line(cx,cy,x,y,blue,2)+circle(x,y,10,blue);}s+=circle(cx,cy,12,teal)+txt(25,139,"Star (schematic)",14,{bold:true});
  s+=txt(25,289,"14-node constructed panel",14,{bold:true});
  for(let i=0;i<2;i++){const y=307+i*38,n=[d.f5.topology.chain_retained,d.f5.topology.star_retained][i];s+=txt(25,y+16,["Chain","Star"][i],13)+rect(90,y,305,20,pale)+rect(90,y,305*n,20,blue)+txt(406,y+15,n.toFixed(3),13,{bold:true});}
  s+=txt(25,399,"Mean retained reachability after single-node removal",12,{fill:muted})+line(476,48,476,412,pale,2);
  const x0=555,x1=928,y0=60,y1=320,xf=w=>x0+(x1-x0)*(w-1)/2,yf=v=>y1-(y1-y0)*(v-1)/2;
  for(let v of [1,1.5,2,2.5,3])s+=line(x0,yf(v),x1,yf(v),pale)+txt(x0-8,yf(v)+4,v,12,{anchor:"end"});
  for(let w of [1,2,3])s+=line(xf(w),y1,xf(w),y1+6)+txt(xf(w),y1+22,w,12,{anchor:"middle"});
  s+=line(x0,y0,x0,y1)+line(x0,y1,x1,y1)+txt(740,360,"Duration of first period (total = 4)",14,{anchor:"middle"})+`<text transform="translate(508 190) rotate(-90)" font-size="13" fill="${ink}" text-anchor="middle">Required movement capacity</text>`;
  const path=(f,col,w,dash)=>`<path d="${Array.from({length:101},(_,i)=>{const t=1+i*2/100;return (i?"L":"M")+xf(t).toFixed(3)+","+yf(f(t)).toFixed(3);}).join(" ")}" stroke="${col}" stroke-width="${w}" fill="none" ${dash?'stroke-dasharray="6 4"':""}/>`;
  const p1=t=>Math.max(1/t,3/(4-t)),p2=t=>Math.max(3/t,1/(4-t));
  s+=path(p1,blue,1.6,true)+path(p2,amber,1.6,true)+path(t=>Math.min(p1(t),p2(t)),teal,3,false);
  s+=circle(xf(2),yf(1.5),4.5,teal)+txt(xf(2),yf(1.5)-12,"Interior worst: 1.5",13,{anchor:"middle",bold:true})+txt(555,386,"Dashed: two fixed paths (1, 3), (3, 1)",12,{fill:muted})+txt(555,404,"Solid: best path for each known schedule",12,{fill:teal});
  fig["figure_5.svg"]=s+end;
  // Fig. 6: unresolved states and assay requirement distributions.
  s=start(960,435,"Future-target evidence requirements and full parameter recovery");
  s+=heading(25,32,"a  Can current-state evidence resolve the response?")+heading(535,32,"b  Exact parameter assays");
  let bw6=320;
  for(let i=0;i<3;i++){let a=d.f6.present_state_resolvable[i],b=d.f6.present_state_insufficient[i],y=80+85*i;s+=txt(25,y,d.f6.transformations[i],15,{bold:true})+rect(25,y+11,bw6,28,pale)+rect(25,y+11,bw6*a/270,28,teal,"none",0)+rect(25+bw6*a/270,y+11,bw6*b/270,28,rose,"none",0)+txt(355,y+30,`${a} + ${b}`,15,{bold:true});}
  s+=rect(25,345,13,13,teal)+txt(46,356,"Resolvable with complete current state",13)+rect(25,369,13,13,rose)+txt(46,380,"Not resolvable with complete current state",13)+txt(25,406,"Among unresolved binary truth cases; expanded W₁",12,{fill:muted})+line(495,48,495,410,pale,2);
  let h0=185,base=265,x0b=560,step=49,max=250;
  for(let n of [0,100,200]){let y=base-h0*n/max;s+=line(x0b-12,y,914,y,pale)+txt(x0b-18,y+4,n,11,{anchor:"end"});}
  for(let i=1;i<=7;i++){let n=d.f6.full_parameter_burden[String(i)],h=h0*n/max,x=x0b+(i-1)*step;s+=rect(x,base-h,32,h,i===d.f6.full_parameter_median?teal:blue,"none",1)+txt(x+16,base-h-6,n,11,{anchor:"middle"})+txt(x+16,base+19,i,12,{anchor:"middle"});}
  s+=txt(535,59,"Full parameter-world recovery (n = 768)",13,{bold:true})+txt(730,304,"Number of assays (median = 5)",13,{anchor:"middle"});
  s+=txt(535,341,"Maximum for binary target",14,{bold:true});for(let i=0;i<3;i++)s+=txt(535,365+22*i,`${d.f6.transformations[i]}: ${d.f6.parameter_maxima[i]}`,13);
  fig["figure_6.svg"]=s+end;
  return fig;
}
const root=path.dirname(fileURLToPath(import.meta.url));
const d=JSON.parse(fs.readFileSync(path.join(root,'FIGURE_DATA_V1.json'),'utf8'));
const out=path.join(root,'figures');fs.mkdirSync(out,{recursive:true});
for(const [name,svg] of Object.entries(buildFigures(d)))fs.writeFileSync(path.join(out,name),svg);
