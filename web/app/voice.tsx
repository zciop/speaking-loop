'use client';
import {useState,useRef,useEffect} from 'react';
const locales:Record<string,string>={vi:'vi-VN',th:'th-TH',es:'es-ES',fr:'fr-FR',de:'de-DE',ko:'ko-KR',en:'en-US',ja:'ja-JP','zh-Hans':'zh-CN','zh-Hant':'zh-TW'};
export default function Voice({target,onTranscript,text}:{target:string,onTranscript:(s:string)=>void,text:string}){
 const [status,S]=useState(''),[recording,R]=useState(false);
 const rec=useRef<MediaRecorder|null>(null),stream=useRef<MediaStream|null>(null),timer=useRef<ReturnType<typeof setTimeout>|null>(null);
 useEffect(()=>()=>{if(timer.current)clearTimeout(timer.current);if(rec.current){rec.current.onstop=null;if(rec.current.state!=='inactive')rec.current.stop()}stream.current?.getTracks().forEach(t=>t.stop());window.speechSynthesis?.cancel()},[]);
 async function start(){
  if(recording)return;
  try{const media=await navigator.mediaDevices.getUserMedia({audio:true});stream.current=media;const recorder=new MediaRecorder(media);rec.current=recorder;const chunks:Blob[]=[];
   recorder.ondataavailable=e=>chunks.push(e.data);
   recorder.onstop=async()=>{if(timer.current)clearTimeout(timer.current);media.getTracks().forEach(t=>t.stop());R(false);S('인식 중');try{const response=await fetch('/backend/voice/transcribe/'+target,{method:'POST',body:new Blob(chunks,{type:recorder.mimeType})});if(!response.ok)throw Error('음성 인식 서버를 확인하세요');const data=await response.json();if(data.transcript)onTranscript(data.transcript);S(data.transcript?'인식 완료 · 발음 평가는 아님':'음성이 감지되지 않았습니다')}catch(e){S(String(e))}};
   recorder.start();R(true);S('듣는 중');timer.current=setTimeout(()=>{if(recorder.state==='recording')recorder.stop()},55000);
  }catch(e){stream.current?.getTracks().forEach(t=>t.stop());S('마이크를 사용할 수 없습니다')}
 }
 function speak(){if(!('speechSynthesis' in window)){S('음성 재생 미지원');return}const u=new SpeechSynthesisUtterance(text);u.lang=locales[target];window.speechSynthesis.cancel();u.onerror=()=>S('음성 재생 실패');window.speechSynthesis.speak(u)}
 return <div><button disabled={recording} onClick={start}>마이크 시작</button><button disabled={!recording} onClick={()=>{if(rec.current?.state==='recording')rec.current.stop()}}>녹음 종료</button><button disabled={!text||recording} onClick={speak}>예문 듣기</button><p aria-live="polite">{status}</p></div>
}
