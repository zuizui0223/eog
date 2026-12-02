// Frozen figure-data reconstruction; Node standard library only.
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
function derive(raw,pins){
 const check=(v,msg)=>{if(!v)throw Error(msg)};
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const keys=["geographic_km","environmental_units","barrier_permission"];
 const lex=(a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2];
 const dominates=(a,b)=>a.every((x,i)=>x<=b[i])&&a.some((x,i)=>x<b[i]);
 const pareto=xs=>xs.filter(x=>!xs.some(y=>dominates(y,x))).sort(lex);
 const grid=(edges,base)=>{const axes=keys.map(k=>[...new Set([base[k],...edges.filter(e=>!e.hard_unavailable).map(e=>e[k]).filter(v=>v>base[k])])].sort((a,b)=>a-b));return axes[0].flatMap(a=>axes[1].flatMap(b=>axes[2].map(c=>[a,b,c])))};
 const reachable=(edges,source,positive,H,theta,hard=[])=>{let seen=new Set(source);for(let i=0;i<H;i++){const add=[];for(const e of edges){if(!e.hard_unavailable&&!hard.some(([s,t])=>e.source===s&&e.target===t)&&seen.has(e.source)&&keys.every((k,j)=>e[k]<=theta[j]))add.push(e.target);}for(const x of add)seen.add(x);}return positive.every(p=>seen.has(p));};
 const inc=(theta,b)=>theta.map((x,i)=>x-b[keys[i]]);
 let m=raw.mrr.input_contract,b=m.baseline_limits,ed=m.candidate_directed_edges,H=m.max_steps;
 const g=grid(ed,b),f=g.filter(t=>reachable(ed,m.source_ids,m.positive_occurrence_ids,H,t));
 const extension=[...ed,{source:"A",target:"C",geographic_km:15,environmental_units:1,barrier_permission:0,hard_unavailable:false}];
 const g2=grid(extension,b),f2pre=g2.filter(t=>reachable(extension,m.source_ids,m.positive_occurrence_ids,H,t)),f2=g2.filter(t=>reachable(extension,m.source_ids,[...m.positive_occurrence_ids,"C"],H,t));
 const baseFront=pareto(f.map(t=>inc(t,b))),extendedFront=pareto(f2.map(t=>inc(t,b)));
 check(eq(baseFront,[[0,0,1],[0,1,0],[20,0,0]])&&eq(extendedFront,[[5,0,1],[5,1,0],[20,0,0]]),"MRR reproduction");
 check(eq([g.length,f.length,g2.length,f2pre.length,f2.length],[8,7,12,10,7]),"MRR count");
 const a=raw.analyst,ga=grid(a.candidate_edges,a.common_baseline);
 const hypotheses=a.alternative_fixed_singleton_sources.flatMap(s=>a.graph_variants.map(v=>({source:s,hard:v.hard_unavailable_edges})));
 const flags=ga.map(t=>hypotheses.map(h=>reachable(a.candidate_edges,h.source,a.observed_positives,a.max_steps,t,h.hard)));
 const some=pareto(ga.filter((_,i)=>flags[i].some(Boolean)).map(t=>inc(t,a.common_baseline)));
 const all=pareto(ga.filter((_,i)=>flags[i].every(Boolean)).map(t=>inc(t,a.common_baseline)));
 check(eq(some,[[0,0,1],[0,1,0],[15,0,0]])&&eq(all,[[15,1,0],[20,0,0]]),"source/analyst frontier reproduction");
 const h=raw.hop.nontrivial_frozen_generator_result,geo=raw.geometry,p=raw.sources,cu=raw.cuts.stress,re=raw.repair.stress,co=raw.cost.gateway.find(x=>x.sites===96),o=raw.opportunity.primary_cutoff_t2_future_t5_maturity,as=raw.assay;
 check(h.denominators.graph_panels===192&&h.denominators.threshold_worlds===2172&&h.graphs_with_gap_increase_at_some_interior_horizon===120,"hop receipt");
 check(geo.denominators.current_G_fibres===129&&geo.span_response.M.opposite_sign_fibres===5,"geometry receipt");
 check(p.eligible_row_count===384&&p.row_level_counts.coverage_insurance_tradeoff===280,"source receipt");
 check(cu.system_target_possible===256&&cu.possible_loss_only_higher_order===72&&cu.possible_loss_uncuttable===32,"cut receipt");
 check(re.robust_eligible===20&&re.robust_repair_greater===18&&re.robust_full_damage_infeasible===460,"repair receipt");
 check(co.possible_cost===2&&co.robust_cost===14,"cost receipt");
 check(as.design.scored_unresolved_fibers===67&&as.finite_repeat_exact_robust_separation_count===0,"assay receipt");
 const repeats=Object.values(as.by_transformation).reduce((n,x)=>n+x.n1_above_threshold_then_repetition_crosses_fibers,0);
 const cal=Object.values(as.by_transformation).reduce((n,x)=>n+x.calibration_strict_total_cost_saving_fibers,0);
 check(repeats===67&&cal===0,"assay risk and calibration receipt");
 check(o.target_uncertain_worlds===126&&o.fixed_source_blind_random.tag_opportunity_worlds===105&&o.fixed_source_blind_random.info_positive_worlds===6&&o.cutoff_occupied_confluence.tag_opportunity_worlds===8&&o.cutoff_occupied_confluence.info_positive_worlds===8,"as-of opportunity receipt");
 const old=raw.prior;check(eq(old.f3.counts,[25,174,636])&&eq(old.f5.schedule.demand_vectors,[[1,3],[3,1]]),"pinned V1 figure data");
 return {schema:"eog.unified_figure_data.v2",scope:"Derived from pinned frozen receipts and independent recomputation of the small MRR witnesses. No new ecological scoring or independent biological replication.",sources:pins,
 f2:{baseline:[10,1,0],base_frontier:baseFront,added_positive_frontier:extendedFront,some_frontier:some,all_frontier:all,counts:{initial:[f.length,g.length],same_extended_graph_before:f2pre.length,after:f2.length,total:g2.length,source_analyst_decisions:ga.length*hypotheses.length},hop:{panels:h.denominators.graph_panels,worlds:h.denominators.threshold_worlds,increasing:h.graphs_with_gap_increase_at_some_interior_horizon,mean:h.mean_ambiguity_hops,refuted_cycle_greater:true}},
 f3:{...old.f3,release_axes:old.f4.release_axes,release_identification:old.f4.release_identification,structured_identification:old.f4.structured_identification},
 f4:{geometry:{denominator:geo.denominators.current_G_fibres,counts:["A","B","M"].map(k=>[geo.span_response[k].map_identified,geo.span_response[k].direction_identified]),opposite_M:geo.span_response.M.opposite_sign_fibres},placement:{denominator:p.eligible_row_count,clustered:p.mean_profiles.clustered["2_sources"],dispersed:p.mean_profiles.dispersed["2_sources"],tradeoff:p.row_level_counts.coverage_insurance_tradeoff},dormant:old.f4.dormant},
 f5:{schedule:old.f5.schedule,topology:old.f5.topology,cuts:{possible:cu.system_target_possible,min_size:[cu.possible_min_size_1,cu.possible_min_size_2,cu.possible_min_size_3],uncuttable:cu.possible_loss_uncuttable},repair:{eligible:re.robust_eligible,greater:re.robust_repair_greater,equal:re.robust_repair_equal,intact_infeasible:re.robust_full_damage_infeasible,total:re.systems*2},cost:{sites:co.sites,possible:co.possible_cost,robust:co.robust_cost}},
 f6:{...old.f6,assay_risk:{unresolved:as.design.scored_unresolved_fibers,exact:as.finite_repeat_exact_robust_separation_count,risk:repeats,calibration_saving:cal,threshold:as.design.risk_threshold},cutoff:{uncertain:o.target_uncertain_worlds,random:[o.fixed_source_blind_random.tag_opportunity_worlds,o.fixed_source_blind_random.info_positive_worlds],confluence:[o.cutoff_occupied_confluence.tag_opportunity_worlds,o.cutoff_occupied_confluence.info_positive_worlds]}}};
}
const here=path.dirname(fileURLToPath(import.meta.url));
const root=path.resolve(here,'../..');
const pins={
  "prior": {
    "ref": "cd0a0579d40269e14acfa856880b6d220d7b6dc3",
    "path": "manuscript/unified_eog/FIGURE_DATA_V1.json",
    "blob_sha": "e26d580b4787ceb0176f3dcbbbff0bf6a16435ca",
    "local_path": "manuscript/unified_eog/FIGURE_DATA_V1.json"
  },
  "mrr": {
    "ref": "39bf420cc83465165678c2f202b11ba8ea250e6d",
    "path": "validation/occurrence_conditioned_minrelax_v1/protocol_v1.json",
    "blob_sha": "48c313530fbb2eedc6acd78d079ae8df47137ae5",
    "local_path": "validation/occurrence_conditioned_minrelax_v1/protocol_v1.json"
  },
  "analyst": {
    "ref": "39bf420cc83465165678c2f202b11ba8ea250e6d",
    "path": "validation/occurrence_conditioned_source_analyst_v2/protocol_v2.json",
    "blob_sha": "bbb6971517cdeda32bf28711556e60ca4dfc38d3",
    "local_path": "validation/occurrence_conditioned_source_analyst_v2/protocol_v2.json"
  },
  "hop": {
    "ref": "39bf420cc83465165678c2f202b11ba8ea250e6d",
    "path": "validation/occurrence_conditioned_source_minrelax_v4/frozen_aggregate_summary_v4.json",
    "blob_sha": "6286275a37c614c21434a349293aafe349821c0a",
    "local_path": "validation/occurrence_conditioned_source_minrelax_v4/frozen_aggregate_summary_v4.json"
  },
  "geometry": {
    "ref": "39bf420cc83465165678c2f202b11ba8ea250e6d",
    "path": "validation/bam_geometry_response_envelopes_v1/result_receipt.json",
    "blob_sha": "6db09ea90d5a3993946f363e6967ead3383f46a9",
    "local_path": "validation/bam_geometry_response_envelopes_v1/result_receipt.json"
  },
  "sources": {
    "ref": "39bf420cc83465165678c2f202b11ba8ea250e6d",
    "path": "validation/eog_original_idea_source_placement_v18/result_summary_v18.json",
    "blob_sha": "b6207de6a8da6367a9ca2500d54c8b9126842d61",
    "local_path": "validation/eog_original_idea_source_placement_v18/result_summary_v18.json"
  },
  "cuts": {
    "ref": "82ca3e5e12c36f82c8c366ea141c05ac947426ec",
    "path": "validation/temporal_landscape_minimal_cuts_v4/result.json",
    "blob_sha": "0201822d0dc9bd801179d83c060069b96afc1ea0",
    "local_path": "manuscript/unified_eog/source_receipts_v2/cuts.json"
  },
  "repair": {
    "ref": "82ca3e5e12c36f82c8c366ea141c05ac947426ec",
    "path": "validation/temporal_landscape_restoration_v5/result.json",
    "blob_sha": "179013e14ad969c7a0123289e9d17027fe137ad6",
    "local_path": "manuscript/unified_eog/source_receipts_v2/repair.json"
  },
  "cost": {
    "ref": "82ca3e5e12c36f82c8c366ea141c05ac947426ec",
    "path": "validation/temporal_landscape_mincost_v7/result.json",
    "blob_sha": "de76e2218881e5df4c21f8b37914f0a5470d1720",
    "local_path": "manuscript/unified_eog/source_receipts_v2/cost.json"
  },
  "opportunity": {
    "ref": "39bf420cc83465165678c2f202b11ba8ea250e6d",
    "path": "validation/eog_original_idea_source_opportunity_v45/result_frozen_v45.json",
    "blob_sha": "11791aaf4d27701fb5e55ef179f3d52bfd132e4d",
    "local_path": "validation/eog_original_idea_source_opportunity_v45/result_frozen_v45.json"
  },
  "assay": {
    "ref": "39bf420cc83465165678c2f202b11ba8ea250e6d",
    "path": "validation/bam_stochastic_assay_risk_v1/result_summary_v1.json",
    "blob_sha": "d16c4638675618907bc358916aa77a037a027bcc",
    "local_path": "validation/bam_stochastic_assay_risk_v1/result_summary_v1.json"
  }
};
const raw={};
for(const [key,p] of Object.entries(pins)){
  const bytes=fs.readFileSync(path.join(root,p.local_path));
  const sha=createHash('sha1').update(Buffer.from('blob '+bytes.length+'\0')).update(bytes).digest('hex');
  if(sha!==p.blob_sha)throw Error('source changed: '+key);
  raw[key]=JSON.parse(bytes.toString('utf8'));
}
const generated=JSON.stringify(derive(raw,pins),null,2)+'\n';
const target=path.join(here,'FIGURE_DATA_V2.json');
if(process.argv.includes('--check')){if(fs.readFileSync(target,'utf8')!==generated)throw Error('figure data mismatch');console.log('V2 figure data: exact replay');}else fs.writeFileSync(target,generated);
