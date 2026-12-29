'use client';
import {useState,useRef,useEffect} from 'react';
import {voiceLabels} from './locales';
const locales:Record<string,string>={vi:'vi-VN',th:'th-TH',es:'es-ES',fr:'fr-FR',de:'de-DE',ko:'ko-KR',en:'en-US',ja:'ja-JP','zh-Hans':'zh-CN','zh-Hant':'zh-TW'};
async function pcm(blob:Blob){
 const ac=new AudioContext();
 try{
 const b=await ac.decodeAudioData(await blob.arrayBuffer());
 const rate=16000,n=Math.min(Math.floor(b.duration*rate),rate*60);
 const out=new ArrayBuffer(44+n*2),v=new DataView(out);
 const str=(offset:number,s:string)=>{for(let i=0;i<s.length;i++)v.setUint8(offset+i,s.charCodeAt(i))};
 str(0,'RIFF');v.setUint32(4,36+n*2,true);str(8,'WAVE');str(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,rate,true);v.setUint32(28,rate*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);str(36,'data');v.setUint32(40,n*2,true);
 const channels=Array.from({length:b.numberOfChannels},(_,i)=>b.getChannelData(i));
 for(let i=0;i<n;i++){const j=Math.min(b.length-1,Math.floor(i*b.sampleRate/rate));const x=channels.reduce((sum,c)=>sum+c[j],0)/channels.length;v.setInt16(44+i*2,Math.round(Math.max(-1,Math.min(1,x))*32767),true)}
 return out;
 }finally{await ac.close()}
}
type Pitch={prosody?:{status:string,median_hz?:number,range_semitones?:number},pitch:{seconds:number,hz:number}[],quality:{duration_seconds:number,rms_dbfs:number|null,clipping_fraction:number}};
export default function Voice({target,onTranscript,text,token='',locale='ko'}:{locale?:string,token?:string,target:string,onTranscript:(s:string)=>void,text:string}){
 const [reference,SetReference]=useState<File|null>(null),[learnerAudio,SetLearnerAudio]=useState<ArrayBuffer|null>(null),[comparison,SetComparison]=useState<{status:string,reference_contour:number[]|null,learner_contour:number[]|null,mean_absolute_difference_semitones:number|null,reference_timing:{active_seconds:number,quiet_seconds:number},learner_timing:{active_seconds:number,quiet_seconds:number}}|null>(null),[comparing,SetComparing]=useState(false);
 const vl=voiceLabels[locale]||voiceLabels.ko;
 const auth:Record<string,string>=token?{Authorization:'Bearer '+token}:{};
 const [repeat,Q]=useState(false),[alignment,L]=useState<{operation:string,expected:string,recognized:string}[]>([]);
 const [segments,SetSegments]=useState<{start:number,end:number,text:string}[]>([]);
 const [pitch,P]=useState<Pitch|null>(null),[analysis,A]=useState('');
 const [status,S]=useState(''),[recording,R]=useState(false);
 const locked=useRef(false),alive=useRef(true);const [processing,F]=useState(false);
 const rec=useRef<MediaRecorder|null>(null),stream=useRef<MediaStream|null>(null),timer=useRef<ReturnType<typeof setTimeout>|null>(null);
 useEffect(()=>{alive.current=true;return ()=>{alive.current=false;if(timer.current)clearTimeout(timer.current);if(rec.current){rec.current.onstop=null;if(rec.current.state!=='inactive')rec.current.stop()}stream.current?.getTracks().forEach(t=>t.stop());window.speechSynthesis?.cancel()}},[]);
 async function start(){
  if(locked.current||comparing)return;SetLearnerAudio(null);SetComparison(null);locked.current=true;F(true);P(null);A('');L([]);SetSegments([]);
  try{const media=await navigator.mediaDevices.getUserMedia({audio:true});if(!alive.current){media.getTracks().forEach(t=>t.stop());return}stream.current=media;const recorder=new MediaRecorder(media);rec.current=recorder;const chunks:Blob[]=[];
   recorder.ondataavailable=e=>chunks.push(e.data);
   recorder.onstop=async()=>{if(timer.current)clearTimeout(timer.current);media.getTracks().forEach(t=>t.stop());R(false);S(vl[5]);const blob=new Blob(chunks,{type:recorder.mimeType});
   const pitchJob=(async()=>{try{const wav=await pcm(blob);if(!alive.current)return;SetLearnerAudio(wav);const r=await fetch('/backend/voice/pitch',{method:'POST',headers:auth,body:wav});if(!r.ok)throw Error();const x=await r.json();if(!alive.current)return;P(x);A('피치 추출 완료')}catch{A('피치 분석을 사용할 수 없습니다')}})();
   try{const response=await fetch('/backend/voice/transcribe/'+target,{method:'POST',headers:auth,body:blob});if(!response.ok)throw Error('음성 인식 서버를 확인하세요');const data=await response.json();if(!alive.current)return;SetSegments(Array.isArray(data.segments)?data.segments:[]);if(data.transcript){onTranscript(data.transcript);if(repeat&&text){const r=await fetch('/backend/voice/repetition',{method:'POST',headers:{...auth,'Content-Type':'application/json'},body:JSON.stringify({target,reference:text,transcript:data.transcript})});if(r.ok)L((await r.json()).alignment)}}S(data.transcript?vl[8]:vl[7])}catch(e){if(alive.current)S(String(e))}finally{await pitchJob;locked.current=false;if(alive.current)F(false)}};
   recorder.start();R(true);S(vl[4]);timer.current=setTimeout(()=>{if(recorder.state==='recording')recorder.stop()},55000);
  }catch(e){stream.current?.getTracks().forEach(t=>t.stop());locked.current=false;F(false);S(vl[6])}
 }
 async function compare(){if(!reference||!learnerAudio||comparing)return;SetComparing(true);SetComparison(null);try{if(reference.size>8*1024*1024)throw Error('참조 파일은 8MB 이하로 선택하세요');const ref=await pcm(reference);const header=new ArrayBuffer(4);new DataView(header).setUint32(0,ref.byteLength);const r=await fetch('/backend/voice/compare',{method:'POST',headers:auth,body:new Blob([header,ref,learnerAudio])});if(!r.ok)throw Error('음성 비교 실패');if(alive.current)SetComparison(await r.json())}catch(e){if(alive.current)S(String(e))}finally{if(alive.current)SetComparing(false)}}
 function speak(){if(!('speechSynthesis' in window)){S('음성 재생 미지원');return}const u=new SpeechSynthesisUtterance(text);u.lang=locales[target];window.speechSynthesis.cancel();u.onerror=()=>S(vl[9]);window.speechSynthesis.speak(u)}
 return <div><label><input type="checkbox" checked={repeat} disabled={recording||!text} onChange={e=>Q(e.target.checked)}/>{vl[0]}</label><button disabled={processing||comparing} onClick={start}>{vl[1]}</button><button disabled={!recording} onClick={()=>{if(rec.current?.state==='recording')rec.current.stop()}}>{vl[2]}</button><button disabled={!text||recording} onClick={speak}>{vl[3]}</button><p aria-live="polite">{status}</p><p role="status">{analysis}</p>{segments.length>0&&<section><h3>녹음에서 인식한 구간</h3>{segments.map((s,i)=><p key={i}><small>{s.start.toFixed(1)}–{s.end.toFixed(1)}초</small> · {s.text}</p>)}<p>자동 인식 구간이며 실제 발음 정확도와 다를 수 있습니다.</p></section>}{alignment.length>0&&<div><h3>인식된 문장 비교</h3>{alignment.map((a,i)=><p key={i}>{a.operation==='equal'?'일치':a.operation==='delete'?'누락 가능':a.operation==='insert'?'추가 인식':'다르게 인식'}: {a.expected||'—'} / {a.recognized||'—'}</p>)}<p>음성 인식 오류일 수 있으며 발음 점수가 아닙니다.</p></div>}{pitch&&<div><h3>내 목소리의 높낮이</h3>{pitch.prosody?.status==='descriptive'?<p>중앙 피치 {pitch.prosody.median_hz} Hz · 높낮이 범위 {pitch.prosody.range_semitones} 반음</p>:<p>높낮이를 요약하기에 음성 근거가 부족합니다.</p>}<p>녹음 {pitch.quality.duration_seconds.toFixed(1)}초 · 클리핑 {(pitch.quality.clipping_fraction*100).toFixed(1)}%</p><svg viewBox="0 0 320 120" role="img" aria-label="실험적 기본 주파수 분포">{pitch.pitch.map((p,i)=><circle key={i} cx={10+300*p.seconds/Math.max(.1,pitch.quality.duration_seconds)} cy={110-100*(p.hz-70)/330} r="2" fill="currentColor"/>)}</svg><p>{pitch.pitch.length?'70–400 Hz 범위의 추정 피치':'신뢰할 수 있는 피치가 감지되지 않았습니다.'} 발음·성조 점수가 아닙니다.</p></div>}<section><h3>참조 음성과 비교</h3><p>같은 문장을 녹음한 참조 음성을 선택하세요. 발음 점수가 아닌 상대 높낮이 비교입니다.</p><input aria-label="참조 음성" type="file" accept="audio/*" disabled={comparing||processing} onChange={e=>{SetReference(e.target.files?.[0]||null);SetComparison(null)}}/><button disabled={!reference||!learnerAudio||processing||comparing} onClick={compare}>음높이 비교</button>{comparison&&<div>{comparison.status==='available'&&comparison.reference_contour&&comparison.learner_contour?<><svg viewBox="0 0 320 140" role="img" aria-label="참조와 학습자 상대 음높이 비교">{[comparison.reference_contour,comparison.learner_contour].map((values,i)=><polyline key={i} points={values.map((v,j)=>`${10+300*j/(values.length-1)},${70-2.5*v}`).join(' ')} fill="none" stroke={i?'#b45309':'#15803d'} strokeWidth="2" strokeDasharray={i?'4 3':undefined}/>)}</svg><p>실선: 참조 · 점선: 내 음성</p><p>평균 상대 음높이 차이 {comparison.mean_absolute_difference_semitones} 반음</p><p>참조: 소리 {comparison.reference_timing.active_seconds}초 · 조용한 구간 {comparison.reference_timing.quiet_seconds}초</p><p>내 음성: 소리 {comparison.learner_timing.active_seconds}초 · 조용한 구간 {comparison.learner_timing.quiet_seconds}초</p><p>고정 음량 기준이며 실제 발화 시간이나 발음 정확도가 아닙니다.</p></>:<p>비교할 유성음 근거가 부족합니다.</p>}</div>}</section></div>
}
