from pathlib import Path
import json,html
def run(path,out):
 data=json.loads(Path(path).read_text());alerts=[]
 for r in data:
  evidence=[];score=0
  if r['temperature']>45:evidence.append('temperature above 45 C');score+=.35
  if r['smoke_index']>.5:evidence.append('smoke index above threshold');score+=.35
  if r['air_quality']>180:evidence.append('air quality deterioration');score+=.2
  if r['vibration']>.7:evidence.append('abnormal vibration');score+=.1
  hazard='CRITICAL' if score>=.8 else 'HIGH' if score>=.6 else 'WATCH' if score>=.35 else 'NORMAL';alerts.append({'node':r['node'],'hazard':hazard,'confidence':round(min(score,1),2),'evidence':evidence,'recommended_action':'Escalate to human operator' if hazard in ['CRITICAL','HIGH'] else 'Continue monitoring'})
 out=Path(out);out.mkdir(exist_ok=True);(out/'hazard_alerts.json').write_text(json.dumps(alerts,indent=2));rows=''.join('<tr><td>'+html.escape(str(a['node']))+'</td><td>'+a['hazard']+'</td><td>'+str(a['confidence'])+'</td><td>'+html.escape('; '.join(a['evidence']) or 'no triggered rule')+'</td><td>'+a['recommended_action']+'</td></tr>' for a in alerts);p=out/'hazard_report.html';p.write_text('<!doctype html><meta charset="utf-8"><title>NeuroMesh</title><style>body{font:16px system-ui;max-width:1100px;margin:40px auto;color:#172554}h1{color:#1d4ed8}table{border-collapse:collapse;width:100%}td,th{border:1px solid #bfdbfe;padding:10px;text-align:left}th{background:#dbeafe}</style><h1>NeuroMesh hazard reasoning report</h1><p>Evidence is shown for every alert. Human emergency procedures remain authoritative.</p><table><tr><th>Node</th><th>Hazard</th><th>Confidence</th><th>Evidence</th><th>Action</th></tr>'+rows+'</table>',encoding='utf-8');return [out/'hazard_alerts.json',p]
