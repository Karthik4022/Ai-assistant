import {useState} from 'react';
import QuizCard from './QuizCard.jsx';
import {shuffle} from '../utils/quizEngine.js';
export default function TopicTest({questions,actions,p,slow=false}){
 const [selected]=useState(()=>{const ids=new Set();return shuffle(questions).filter(q=>{if(ids.has(q.conceptId))return false;ids.add(q.conceptId);return true}).slice(0,10)});
 const [index,setIndex]=useState(0),[answers,setAnswers]=useState({}),[finished,setFinished]=useState(false),[retry,setRetry]=useState(0);
 if(!selected.length)return <div className="empty-state">இந்தத் தலைப்புக்கான வினாக்கள் இன்னும் இல்லை.</div>;
 const record=(q,a)=>setAnswers(s=>({...s,[q.id]:a}));
 const results=selected.map(q=>({unit:q.unit,topicId:q.topicId,id:q.id,selected:answers[q.id]||null,answer:q.answer,isCorrect:answers[q.id]===q.answer}));
 const submit=()=>{actions.addQuiz(results);setFinished(true)};
 const restart=()=>{setAnswers({});setIndex(0);setFinished(false);setRetry(n=>n+1)};
 if(finished){const correct=results.filter(x=>x.isCorrect).length;return <section className="panel"><h2>தலைப்புத் தேர்வு முடிவு: {correct}/{selected.length}</h2><p>{correct===selected.length?'அனைத்தும் சரி! 🎉':'தவறிய வினாக்களைப் பாடத்தில் மீண்டும் பார்த்து முயற்சி செய்யுங்கள்.'}</p><div className="topic-test-review">{selected.map((q,i)=><div key={q.id} className="review-item"><b>{i+1}. {q.prompt}</b><p>உங்கள் விடை: {answers[q.id]||'விடவில்லை'} · சரியான விடை: {q.answer}</p><small>{q.explanation}</small></div>)}</div><button className="btn dark" onClick={restart}>மீண்டும் சோதி ↻</button></section>}
 const q=selected[index];return <section className="panel"><div className="section-heading"><h2>தலைப்புத் தேர்வு · {index+1}/{selected.length}</h2><b>{Object.keys(answers).length} விடைகள்</b></div><QuizCard key={`${q.id}-${retry}`} question={q} index={index} initialSelection={answers[q.id]||null} slow={slow} bookmarked={p.questionBookmarks.includes(q.id)} onBookmark={id=>actions.toggle('questionBookmarks',id)} onAnswer={record}/><div className="pager"><button className="btn white" disabled={!index} onClick={()=>setIndex(index-1)}>← முந்தைய</button>{index<selected.length-1?<button className="btn dark" disabled={!answers[q.id]} onClick={()=>setIndex(index+1)}>அடுத்தது →</button>:<button className="btn primary" disabled={Object.keys(answers).length!==selected.length} onClick={submit}>முடிவைக் காண் →</button>}</div></section>
}
